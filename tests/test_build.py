import io
import json
import subprocess
import sys
import unittest
from contextlib import redirect_stdout
from datetime import date, timedelta
from unittest.mock import patch

from scripts import build


class CatalogTests(unittest.TestCase):
    def test_shared_navigation(self):
        snapshot = build.site_snapshot([])
        links = [item for group in snapshot['navigation'] for item in group['collections']]
        self.assertCountEqual([item['slug'] for item in links], list(build.COLLECTIONS))
        tags = [item['tag'] for item in links if item['slug'] not in build.DERIVED_COLLECTIONS]
        self.assertEqual(tags, snapshot['groups'])
        self.assertEqual(len(tags), len(set(tags)))
        self.assertNotIn('China Zone', tags)

    def test_campaign_and_activation_boundaries(self):
        rows = json.loads((build.ROOT / 'data/resources.json').read_text(encoding='utf-8'))
        by_id = {r['id']: r for r in rows}
        trial = by_id['ant-maas-alipay-winter']
        if trial['status'] == 'pending':
            self.assertNotIn('ends_on', trial)
            self.assertFalse(build.site_snapshot([trial])['rows'])
        past = dict(by_id['tencent-tokenhub'], ends_on=date.today().isoformat())
        self.assertFalse(build.site_snapshot([past])['rows'])
        self.assertIn('Pending review for any extension', build.render([past if r['id'] == past['id'] else r for r in rows]).split('<a id="tencent-tokenhub"></a>')[1].split('### ', 2)[1])
        chase = dict(by_id['chase-reserve-apple'], checked_on=date.today().isoformat(),
                     ends_on=(date.today() + timedelta(days=3)).isoformat())
        page = build.collection_page([chase], 'limited')
        self.assertIn('**Activate by ', page)
        self.assertNotIn('**Through ', page)
        with self.assertRaises(AssertionError):
            build.validate([{k: v for k, v in chase.items() if k != 'ends_on'}])

    def test_personal_referrals_and_home(self):
        rows = json.loads((build.ROOT / 'data/resources.json').read_text(encoding='utf-8'))
        row = next(r for r in rows if r['id'] == 'lovable-referral')
        row.update(checked_on=date.today().isoformat(), status='verified')
        home = build.render_home(rows)
        self.assertTrue(home.startswith('# PerkScout: Free APIs, AI Credits & Subscription Perks\n'))
        self.assertIn('products/referrals.md', home)
        page = build.render_referrals(rows)
        for value in ('my personal referral links', 'Your reward', 'My reward', row['referral'], row['sources'][0]):
            self.assertIn(value, page)
        row['ends_on'] = date.today().isoformat()
        self.assertNotIn(row['referral'], build.render_referrals(rows))
        with self.assertRaises(AssertionError):
            build.validate([dict(row, referral='https://lovable.dev.example.com/invite/abc')])

    def test_product_pass_coverage_and_history(self):
        rows = self.query('--provider', "Lenny's Newsletter", '--status', 'all')
        partners = [row for row in rows if 'pass_tier' in row]
        self.assertEqual(len(partners), len({r['beneficiary'] for r in partners}))
        brands = {r['beneficiary'] for r in partners}
        self.assertTrue({'Warp', 'X', 'Google', 'OpenRouter', 'Fin', 'Stripe'} <= brands)
        for r in rows:
            if r['status'] == 'verified':
                r['checked_on'] = date.today().isoformat()
        page = build.render_hub(rows, "Lenny's Newsletter")
        visible = page.split('## Outside the current list')[0]
        self.assertNotIn('lenny-warp', visible)
        self.assertNotIn('lenny-x)', visible)
        self.assertIn('lenny-warp', page)
        self.assertIn('lenny-x)', page)
        self.assertIn('lenny-openrouter', visible)
        self.assertEqual(page.count('current offers'), 0)
        self.assertIn('current partner offers', page)

    def test_product_logo_credits_and_navigation(self):
        import hashlib
        logos = build.ROOT / 'products/logos'
        icons = json.loads((logos / 'sources.json').read_text(encoding='utf-8'))['icons']
        home = build.render_home([self.row])
        self.assertEqual({i['file'] for i in icons}, {v + '.svg' for v in build.LOGOS.values()})
        for item in icons:
            data = (logos / item['file']).read_text(encoding='utf-8').encode('utf-8')
            self.assertEqual(hashlib.sha256(data).hexdigest(), item['sha256'])
            self.assertIn('products/logos/' + item['file'], home)
        for slug in build.HUBS.values():
            self.assertIn(f'products/{slug}.md', home)

    def test_product_and_partner_queries(self):
        for brand, expected in [('Claude', 'claude-oss'), ('Cursor', 'cursor-build-free'),
                                ('Perplexity', 'perplexity-hp'), ('GitHub', 'copilot-student'),
                                ('Fin', 'lenny-fin')]:
            rows = self.query('--brand', brand, '--status', 'all')
            self.assertIn(expected, {r['id'] for r in rows})

    def test_directories_drop_due_guides(self):
        row = dict(self.row, provider='GitHub', entry='https://example.org', steps=['Go'],
                   ends_on=date.today().isoformat(), id='due-guide')
        self.assertNotIn('due-guide', build.render_directory([row]))
        self.assertNotIn('guide-due-guide', build.render_hub([row], 'GitHub'))

    def test_partner_appears_once_per_brand(self):
        for brand in ('Google', "Lenny's Newsletter"):
            rows = self.query('--brand', brand, '--status', 'all')
            self.assertEqual(sum(r['id'] == 'lenny-google-ai-pro' for r in rows), 1)
        self.assertNotIn('lenny-google-ai-pro', {r['id'] for r in self.query('--provider', 'Google', '--status', 'all')})

    def test_guide_expiry_and_short_review(self):
        r = dict(self.row, provider='Meta', id='demo', entry='https://example.org/',
                 steps=['a', 'b', 'c'], walkthrough='https://example.org/screenshots', review_days=7)
        today = date.today()
        r['checked_on'] = (today - timedelta(days=7)).isoformat()
        self.assertIn('guide-demo', build.render_home([r]))
        self.assertIn(r['walkthrough'], build.render_hub([r], 'Meta'))
        self.assertNotIn('images/demo.svg', build.render_hub([r], 'Meta'))
        r['checked_on'] = (today - timedelta(days=8)).isoformat()
        self.assertNotIn('guide-demo', build.render_home([r]))
        self.assertNotIn(r['entry'], build.render_hub([r], 'Meta'))
        r.update(checked_on=today.isoformat(), ends_on=today.isoformat())
        self.assertNotIn('#demo', build.render_hub([r], 'Meta'))
        self.assertNotIn('guide-demo', build.render_home([r]))

    def test_guides_have_complete_steps(self):
        for changes in (dict(illustration=['one']), dict(review_days=0), dict(entry='file:///tmp')):
            with self.assertRaises(AssertionError):
                build.validate([dict(self.row, **changes)])

    def setUp(self):
        rows = json.loads((build.ROOT / 'data/resources.json').read_text(encoding='utf-8'))
        self.row = dict(rows[0], status='verified', offer='recurring', checked_on=date.today().isoformat())
        self.row.pop('ends_on', None)

    def test_discovery_and_export(self):
        global_row = dict(self.row, zone='global', discover=['Students', 'Discounts'])
        china = dict(self.row, zone='china', id='cn', discover=['Students'])
        stale = dict(global_row, id='past', ends_on=date.today().isoformat())
        unknown = dict(global_row, id='unknown', zone='unconfirmed')
        rows = [global_row, china, stale, unknown]
        build.validate(rows)
        lines = build.discovery_index(rows)
        student = lines[lines.index('### Students') + 4]
        self.assertIn(global_row['id'], student)
        self.assertNotIn('(#cn)', student)
        self.assertIn('### China Zone', lines)
        export = build.site_snapshot(rows)['rows']
        self.assertEqual([r['id'] for r in export], [global_row['id'], 'cn'])
        self.assertEqual(export[0]['due'], build.review_due(global_row).isoformat())
        with self.assertRaises(AssertionError):
            build.validate([dict(global_row, discover=['Students', 'Students'])])

    def test_native_collection_pages(self):
        selected = dict(self.row, zone='global', discover=['Students', 'Discounts'])
        china = dict(selected, zone='china', id='china-sample')
        past = dict(selected, id='past', ends_on=date.today().isoformat())
        rows = [selected, china, past]
        home = build.render_home(rows)
        for slug in ('students', 'discounts', 'china'):
            self.assertIn(f'products/{slug}.md', home)
            page = build.collection_page(rows, slug)
            self.assertIn('Official terms', page)
            self.assertNotIn('#past', page)
            self.assertEqual('#china-sample' in page, slug == 'china')
            self.assertEqual(('#' + selected['id']) in page, slug != 'china')
        self.assertNotIn('products/startups.md', home)
        self.assertFalse(set(build.COLLECTIONS) & set(build.HUBS.values()))

    def test_pending_date(self):
        self.row['status'] = 'pending'
        with self.assertRaisesRegex(AssertionError, 'null review date'):
            build.validate([self.row])
        self.row['checked_on'] = None
        build.validate([self.row])

    def test_findings_cannot_store_allowances(self):
        item = dict(registry_id='example', name='Example', catalogs=['registry'], offer_ids=[],
                    finding='Unconfirmed', note='Review needed', sources=['https://example.org'])
        audit = dict(items=[item], fact_source='resources.json', audited_on=date.today().isoformat())
        with patch.object(build.Path, 'read_text', side_effect=lambda **kwargs: json.dumps(audit)):
            build.read_audit([])
            item['allowance'] = 'duplicate'
            with self.assertRaisesRegex(AssertionError, 'Unexpected audit'):
                build.read_audit([])

    def test_review_boundary(self):
        for age, expected in [(90, True), (91, False)]:
            self.row['checked_on'] = (date.today() - timedelta(days=age)).isoformat()
            self.assertEqual(build.fresh(self.row), expected)

    def test_end_date(self):
        self.row['ends_on'] = (date.today() + timedelta(days=1)).isoformat()
        self.assertTrue(build.fresh(self.row))
        self.row['ends_on'] = date.today().isoformat()
        self.assertFalse(build.fresh(self.row))

    def test_warning_window(self):
        with patch('builtins.print') as output:
            for days in (31, 30):
                self.row['ends_on'] = (date.today() + timedelta(days=days)).isoformat()
                build.report_reviews([self.row])
            output.assert_called_once()
            self.assertIn(self.row['id'], output.call_args.args[0])

    def test_active_details(self):
        with patch.object(build, 'read_audit', return_value={'audited_on': date.today().isoformat(), 'items': []}):
            details = build.render([self.row]).split('## Offer details')[1].split('## Pending review')[0]
        self.assertIn(self.row['allowance'], details)
        self.assertIn('Registration:', details)
        self.assertIn('credit card:', details)
        self.assertIn(self.row['checked_on'], details)

    def test_missing_coverage_index(self):
        with patch.object(build.Path, 'is_file', return_value=False):
            with self.assertRaisesRegex(FileNotFoundError, 'search-audit.json'):
                build.render([self.row])

    def test_subscription_label_in_tables_and_filters(self):
        self.row.update(categories=['llm', 'subscription-perks'], credit_card='not-required')
        index = {'audited_on': date.today().isoformat(), 'items': []}
        with patch.object(build, 'read_audit', return_value=index):
            page = build.render([self.row])
        for line in page.splitlines():
            if f'](#{self.row["id"]})' in line:
                self.assertIn(' (paid subscription required)', line)
        self.assertIn('**Recurring allowance:**', page)
        self.assertNotIn('Recurring free quota', page)
        self.assertNotIn('paid subscription required', build.offer_link(dict(self.row, categories=['llm'])))

    def test_home_preserves_offer_links_and_only_features_selected_allowances(self):
        rows = json.loads((build.ROOT / 'data/resources.json').read_text(encoding='utf-8'))
        for row in rows:
            row['allowance'] = f"Test allowance for {row['id']}"
        home = build.render_home(rows)
        catalog = build.render(rows)
        for row in rows:
            with self.subTest(offer=row['id']):
                anchor = f'id="{row["id"]}"'
                self.assertIn(anchor, home)
                self.assertIn(anchor, catalog)
                self.assertIn(f'CATALOG.md#{row["id"]}', home)
                featured = row['id'] in {'google-cloud-welcome', 'codex-students', 'claude-oss',
                                         'you-signup', 'chatgpt-adobe-promo'}
                self.assertEqual((row['allowance'] + ' |') in home, featured and build.fresh(row))

    def test_home_feature_and_counts_follow_review_status(self):
        example = dict(self.row, id='cloudflare-workers-ai', overage='Free requests stop.')
        other = dict(self.row, id='other')
        archived = dict(self.row, id='archived', provider='Archived provider', status='retired')
        rows = [example, other, archived]
        home = build.render_home(rows)
        self.assertTrue(home.startswith('# PerkScout'))
        self.assertIn('raw.githubusercontent.com/kostja94/perkscout/main/data/resources.json', home)
        self.assertIn('Current offers: **2** · Providers: **1**', home)
        self.assertIn(example['overage'], home)
        example['ends_on'] = date.today().isoformat()
        home = build.render_home(rows)
        self.assertIn('Current offers: **1** · Providers: **1**', home)
        self.assertNotIn(example['overage'], home)
        self.assertNotIn('What happens if my script keeps running?', home)
        self.assertIn('id="cloudflare-workers-ai"', home)

    def test_provider_and_task_indexes_cover_each_record(self):
        rows = json.loads((build.ROOT / 'data/resources.json').read_text(encoding='utf-8'))
        catalog = build.render(rows)
        providers, tasks = catalog.split('## Providers\n', 1)[1].split('## Tasks\n', 1)
        tasks = tasks.split('## Browse by conditions\n', 1)[0]
        for row in rows:
            link = f'](#{row["id"]})'
            with self.subTest(offer=row['id']):
                self.assertEqual(providers.count(link), 1)
                for category in row['categories']:
                    heading = build.CATEGORIES[category]
                    section = tasks.split(f'## {heading}\n', 1)[1].split('\n## ', 1)[0]
                    self.assertIn(link, section)

    def test_audit_links_every_referenced_offer_to_catalog(self):
        rows = json.loads((build.ROOT / 'data/resources.json').read_text(encoding='utf-8'))
        audit = build.read_audit(rows)
        page = build.render_audit(rows, audit)
        for item in audit['items']:
            for offer_id in item['offer_ids']:
                with self.subTest(candidate=item['registry_id'], offer=offer_id):
                    self.assertIn(f'CATALOG.md#{offer_id}', page)

    def query(self, *filters):
        output = subprocess.check_output(
            [sys.executable, '-B', str(build.ROOT / 'scripts/build.py'), '--query', *filters],
            cwd=build.ROOT,
        )
        return json.loads(output)

    def test_cloud_credit_and_codex_filters(self):
        google = self.query('--provider', 'Google', '--category', 'cloud-credits', '--status', 'all')
        self.assertTrue({'google-cloud-welcome', 'google-ai-pro-cloud-credit', 'google-ai-ultra-5x',
                         'google-ai-ultra-20x'} <= {r['id'] for r in google})
        codex = self.query('--provider', 'OpenAI', '--client', 'Codex', '--status', 'all')
        codex_ids = {r['id'] for r in codex}
        self.assertIn('openai-codex-for-oss', codex_ids)
        self.assertNotIn('chatgpt-pro-api', codex_ids)

    def test_bright_data_aliases_and_agent_browser_route(self):
        rows = json.loads((build.ROOT / 'data/resources.json').read_text(encoding='utf-8'))
        home, catalog = build.render_home(rows), build.render(rows)
        for alias in ('brightdata-browser', 'brightdata-unlocker', 'brightdata-scraper', 'brightdata-mcp', 'brightdata-agent-browser'):
            with self.subTest(alias=alias):
                results = self.query('--id', alias, '--status', 'all')
                self.assertEqual([r['id'] for r in results], ['brightdata'])
                self.assertIn(alias, results[0]['aliases'])
                for page in (home, catalog):
                    self.assertIn(f'id="{alias}"', page)
        routes = self.query('--product', 'Agent Browser', '--status', 'all')
        self.assertEqual([(r['id'], r['offer']) for r in routes], [('brightdata', 'recurring')])

    def test_lovable_referral_is_separate_from_workspace_grant(self):
        rows = self.query('--provider', 'Lovable', '--status', 'all')
        self.assertTrue({'lovable-referral', 'lovable-workspace-grants'} <= {r['id'] for r in rows})

    def test_old_readme_section_links(self):
        rows = json.loads((build.ROOT / 'data/resources.json').read_text(encoding='utf-8'))
        home = build.render_home(rows)
        for section, target in [('web-search', 'CATALOG.md#web-search'),
                                ('pending-review', 'CATALOG.md#pending-review'),
                                ('search-and-fetch-audit-coverage', 'AUDIT.md')]:
            with self.subTest(section=section):
                self.assertIn(f'id="{section}"', home)
                self.assertIn(target, home)

    def test_default_query_excludes_offer_on_first_unavailable_day(self):
        today = date.today()
        expired = dict(self.row, id='expired', ends_on=today.isoformat())
        active = dict(self.row, id='active', ends_on=(today + timedelta(days=1)).isoformat())
        with patch.object(build.Path, 'read_text', return_value=json.dumps([expired, active])):
            for filters, expected in [([], [('active', 'verified')]),
                                      (['--status', 'pending'], [('expired', 'pending')])]:
                with self.subTest(filters=filters), patch.object(sys, 'argv', ['build.py', '--query', *filters]):
                    output = io.StringIO()
                    with redirect_stdout(output):
                        build.main()
                    self.assertEqual([(r['id'], r['effective_status']) for r in json.loads(output.getvalue())],
                                     expected)
