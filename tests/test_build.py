import json
import unittest
from datetime import date, timedelta
from unittest.mock import patch

from scripts import build


class CatalogTests(unittest.TestCase):
    def setUp(self):
        rows = json.loads((build.ROOT / 'data/resources.json').read_text(encoding='utf-8'))
        self.row = dict(rows[0], status='verified', offer='recurring', checked_on=date.today().isoformat())
        self.row.pop('ends_on', None)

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
