"""Validate the canonical catalog and render its GitHub reading view."""
import argparse
import base64
from datetime import date, timedelta
import json
from pathlib import Path
import sys
from urllib.parse import urlparse

ROOT = Path(__file__).resolve().parents[1]
CATEGORIES = {'web-search': 'Web Search', 'web-scraping': 'Web Scraping',
              'url-fetch': 'URL Fetch', 'browser-infrastructure': 'Browser Infrastructure',
              'site-search': 'Site Search', 'web-data': 'Web Data',
              'llm': 'LLM', 'multimodal': 'Multimodal', 'embeddings': 'Embeddings',
              'subscription-perks': 'Subscription Perks', 'cloud-credits': 'Cloud Credits',
              'developer-tools': 'Developer Tools', 'device-bundles': 'Device Bundles'}
OFFERS = {'ongoing': 'Ongoing free access', 'recurring': 'Recurring allowance',
          'trial': 'One-time trial', 'application': 'Application / promotion',
          'discount': 'Paid discount', 'none': 'No free offer reported'}
CONDITIONS = {'required': 'Required', 'not-required': 'Not required', 'unknown': 'Unknown'}
HUBS = {'OpenAI': 'openai', 'Anthropic': 'claude', 'Google': 'google', 'GitHub': 'github',
        'Cursor': 'cursor', 'Perplexity': 'perplexity', 'Meta': 'meta', 'OpenRouter': 'openrouter',
        "Lenny's Newsletter": 'lenny', 'Revolut': 'revolut'}
LOGOS = {k: 'claude-ai' if k == 'Anthropic' else v for k, v in HUBS.items()
         if v not in ('lenny', 'revolut')}
LABELS = {'Anthropic': 'Claude', 'Meta': 'Meta Muse'}
SECTIONS = {'personal': 'Personal accounts', 'targeted': 'Invitation only',
            'partners': 'Partner offers', 'api': 'API benefits', 'teams': 'Teams and research',
            'other': 'More products and plans'}


def validate(rows):
    assert isinstance(rows, list) and rows, 'Catalog must be a nonempty array'
    ids = set()
    fields = {'id', 'name', 'categories', 'offer', 'allowance', 'registration',
              'credit_card', 'eligibility', 'overage', 'notes', 'sources', 'status', 'checked_on', 'provider', 'product'}
    for r in rows:
        optional = {'discover', 'zone', 'ends_on', 'deadline_type', 'clients', 'aliases', 'routes', 'section', 'beneficiary',
                    'steps', 'walkthrough', 'entry', 'report', 'review_days', 'pass_tier', 'referral'}
        assert r.get('zone', 'unconfirmed') in ('global', 'china', 'unconfirmed')
        tags = r.get('discover', [])
        assert isinstance(tags, list) and len(tags) == len(set(tags)) and set(tags) <= set(DISCOVERY)
        if 'referral' in r:
            prefixes = {'Lovable': 'https://lovable.dev/invite/', 'Suno': 'https://suno.com/invite/@',
                        'Pollo AI': 'https://pollo.ai/invitation-landing?invite_code=',
                        'Cutout.Pro': 'https://www.cutout.pro?vsource=cutout_share-',
                        'PromeAI': 'https://www.promeai.pro/?vsource=i_', 'YouMind': 'https://youmind.com/invite/'}
            prefix = prefixes[r['provider']]
            code = r['referral'].removeprefix(prefix)
            assert r['referral'].startswith(prefix) and code.isascii() and code.isalnum()
        assert set(r) - optional == fields, f'Unexpected fields: {r.get("id")}'
        assert r.get('section', 'other') in SECTIONS
        assert type(r.get('review_days', 90)) is int and 1 <= r.get('review_days', 90) <= 90
        if 'beneficiary' in r:
            assert isinstance(r['beneficiary'], str) and r['beneficiary'].strip() and r['beneficiary'] != r['provider']
        if 'pass_tier' in r:
            assert r['provider'] == "Lenny's Newsletter" and r.get('beneficiary')
            assert r['pass_tier'] in ('both', 'insider')
        if 'steps' in r:
            assert 'entry' in r
            assert isinstance(r['steps'], list) and r['steps'] and all(
                isinstance(v, str) and v.strip() for v in r['steps'])
        for key in ('entry', 'report', 'walkthrough'):
            if key in r:
                assert urlparse(r[key]).scheme == 'https' and urlparse(r[key]).hostname
        if 'report' in r:
            assert r['status'] == 'pending'
        if 'clients' in r:
            clients = r['clients']
            assert isinstance(clients, list) and clients and all(isinstance(c, str) and c.strip() for c in clients)
            assert len({c.casefold() for c in clients}) == len(clients), 'Duplicate client'
        aliases = r.get('aliases', [])
        assert isinstance(aliases, list), 'Aliases must be a list'
        for identifier in [r['id'], *aliases]:
            assert isinstance(identifier, str) and identifier.strip(), 'Empty ID or alias'
            assert identifier not in ids, f'Duplicate ID or alias: {identifier}'
            ids.add(identifier)
        if 'routes' in r:
            assert isinstance(r['routes'], dict) and r['routes'], 'Expected product routes'
            assert all(isinstance(k, str) and k.strip() and isinstance(v, str) and v.strip()
                       for k, v in r['routes'].items()), 'Invalid product route'
        assert r['categories'] and len(set(r['categories'])) == len(r['categories'])
        assert set(r['categories']) <= CATEGORIES.keys()
        assert r['offer'] in OFFERS and r['status'] in {'verified', 'pending', 'not-free', 'retired'}
        assert r['registration'] in CONDITIONS and r['credit_card'] in CONDITIONS
        for key in fields - {'categories', 'sources', 'checked_on'}:
            assert isinstance(r[key], str) and r[key].strip(), f'Empty {key}'
        assert r['sources'] and all(urlparse(s).scheme == 'https' and urlparse(s).netloc for s in r['sources'])
        if r['checked_on'] is not None:
            assert date.fromisoformat(r['checked_on']) <= date.today(), 'Future review date'
        if r['status'] == 'pending':
            assert r['checked_on'] is None, f"Pending offer needs a null review date: {r['id']}"
        if 'deadline_type' in r:
            assert r['deadline_type'] in ('activation', 'review') and 'ends_on' in r
        if 'ends_on' in r:
            date.fromisoformat(r['ends_on'])
        if r['status'] == 'verified':
            assert r['checked_on'] and r['offer'] != 'none', 'Verified offer needs a date and free access'
        if r['status'] in {'not-free', 'retired'}:
            assert r['checked_on'] and r['offer'] == 'none', 'Excluded offers need a review date and no free offer'


def cell(s):
    return str(s).replace('|', '&#124;').replace('\n', ' ')


def review_due(r):
    due = date.fromisoformat(r['checked_on']) + timedelta(days=r.get('review_days', 90) + 1)
    return min(due, date.fromisoformat(r['ends_on'])) if 'ends_on' in r else due


def fresh(r):
    return r['status'] == 'verified' and date.today() < review_due(r)


def report_reviews(rows):
    for r in rows:
        cutoff = date.today() + timedelta(days=min(30, r.get('review_days', 90) // 3))
        if r['status'] == 'verified' and review_due(r) <= cutoff:
            print(f"::warning file=data/resources.json::Review {r['id']} by {review_due(r)}")


def read_audit(rows):
    """Coverage contains references, never a second copy of offer terms."""
    path = ROOT / 'data/search-audit.json'
    if not path.is_file():
        raise FileNotFoundError(f'Required coverage index is missing: {path}')
    audit = json.loads(path.read_text(encoding='utf-8'))
    assert audit['fact_source'] == 'resources.json'
    assert date.fromisoformat(audit['audited_on']) <= date.today()
    ids = {r['id'] for r in rows}
    seen = set()
    for item in audit['items']:
        assert item['registry_id'] not in seen, 'Duplicate audit candidate'
        seen.add(item['registry_id'])
        assert set(item['catalogs']) <= {'registry', 'awesome-ai-tools'}
        if item['offer_ids']:
            assert set(item) == {'registry_id', 'name', 'catalogs', 'offer_ids'}, 'Linked coverage must not duplicate offer facts'
            assert set(item['offer_ids']) <= ids, 'Dangling canonical offer reference'
        else:
            assert set(item) == {'registry_id', 'name', 'catalogs', 'offer_ids', 'finding', 'note', 'sources'}, 'Unexpected audit finding fields'
            assert item['finding'] and item['note'] and item['sources']
            assert all(urlparse(s).scheme == 'https' and urlparse(s).netloc for s in item['sources'])
    return audit


def offer_link(row, page=''):
    link = f'[{row["name"]}]({page}#{row["id"]})'
    if 'subscription-perks' in row['categories']:
        link += ' (paid subscription required)'
    if row['offer'] == 'discount':
        link += ' (paid discount)'
    return link


def effective_status(row):
    if row['status'] == 'verified' and not fresh(row):
        return 'pending'
    return row['status']


def index_link(row, page=''):
    labels = {'pending': 'pending review', 'not-free': 'no confirmed free offer', 'retired': 'retired'}
    label = labels.get(effective_status(row))
    return offer_link(row, page) + (f' ({label})' if label else '')


def product_grid(current):
    items = []
    for brand, icon in LOGOS.items():
        label = LABELS.get(brand, brand)
        count = sum(matches_brand(r, brand) for r in current)
        items.append(f'<td align="center" width="25%"><a href="products/{HUBS[brand]}.md">'
                     f'<img src="products/logos/{icon}.svg" width="44" height="44" alt=""><br>'
                     f'<strong>{label}</strong></a><br><sub>{count} offers</sub></td>')
    return ['<table>', *['<tr>' + ''.join(items[i:i+4]) + '</tr>' for i in range(0, len(items), 4)], '</table>']


def discovery_index(rows):
    active = [r for r in rows if fresh(r)]
    lines = ['## Find a perk', '',
             'Browse by how you qualify. One offer can appear in several collections. Check local eligibility on the detail page.', '']
    for title in [*DISCOVERY, 'China Zone']:
        group = [r for r in active if (r.get('zone') == 'china' if title == 'China Zone'
                 else r.get('zone') == 'global' and title in r.get('discover', []))]
        if group:
            lines += [f'### {title}', '', f'[Compare eligibility and rewards](products/{next(k for k, v in COLLECTIONS.items() if v[1] == title)}.md)', '', ' · '.join(offer_link(r) for r in group), '']
    return lines


COLLECTIONS = {
    'signup': ('Sign-up bonuses', 'Sign-up bonuses', 'See what arrives at registration and what needs verification.'),
    'campaigns': ('Bonus campaigns', 'Bonus campaigns', 'Earn credits, tokens or additional usage by completing a task.'),
    'limited': ('Limited-time offers', 'Limited time', 'Check campaign deadlines separately from the life of your credits.'),
    'discounts': ('Discounts & promo codes', 'Discounts', 'Compare the price you still pay and any plan restrictions.'),
    'invites': ('Invites & referrals', 'Invites & referrals', 'Check what both parties receive and what triggers the reward.'),
    'top-ups': ('Top-up bonuses', 'Top-up bonuses', 'A payment is required before you receive the bonus.'),
    'free-tiers': ('Free tiers', 'Free tiers', 'Find ongoing access and recurring allowances. Check limits before automating.'),
    'trials': ('Trials & starter credits', 'Trials & starter credits', 'Try a product for a fixed period or use a one-time credit.'),
    'membership': ('Membership perks', 'Member perks', 'See what your paid plan or partner purchase already includes.'),
    'students': ('Student deals', 'Students', 'Check enrollment, verification method, eligible countries and renewals.'),
    'startups': ('Startup credits', 'Startups', 'Check company age, funding and partner requirements before applying.'),
    'oss': ('Open source', 'Open source', 'Find grants for open-source projects and individual contributors.'),
    'educators': ('Educators', 'Educators', 'Review teaching and institution requirements.'),
    'research': ('Research', 'Research', 'Check academic affiliations and publication requirements.'),
    'nonprofits': ('Nonprofits', 'Nonprofits', 'Check organization verification and minimum seat counts.'),
    'teams': ('Teams & businesses', 'Teams', 'Compare team plans, workspace ownership and seat requirements.'),
    'community': ('Community programs', 'Other eligibility', 'Explore offers for specific professions and communities.'),
    'china': ('China Zone', 'China Zone', 'Mainland Chinese providers. Account and market restrictions vary by offer.'),
    'no-card': ('No extra card', 'No extra card', 'No additional card is required for this offer. A paid membership may still be needed.'),
    'no-signup': ('No registration', 'No registration', 'Try a service without creating an account. Shared usage limits may apply.'),
}


NAVIGATION = [
    ('Get credits', 'signup campaigns top-ups'),
    ('Try a product', 'free-tiers trials'),
    ('Save on a purchase', 'discounts limited'),
    ('Use an invitation or a membership', 'invites membership'),
    ('Use my school affiliation', 'students educators research'),
    ('Apply for project funding', 'startups oss'),
    ('Check other eligibility', 'nonprofits teams community'),
    ('Reduce signup requirements', 'no-card no-signup'),
    ('Browse mainland Chinese providers', 'china'),
]
DERIVED_COLLECTIONS = {'china', 'no-card', 'no-signup'}
DISCOVERY = [COLLECTIONS[key][1] for _, keys in NAVIGATION
             for key in keys.split() if key not in DERIVED_COLLECTIONS]


def navigation_snapshot():
    return [dict(label=label, collections=[
        dict(slug=key, title=COLLECTIONS[key][0], tag=COLLECTIONS[key][1],
             description=COLLECTIONS[key][2]) for key in keys.split()
    ]) for label, keys in NAVIGATION]


def collection_rows(rows, tag):
    def matches(r):
        if tag == 'China Zone':
            return r.get('zone') == 'china'
        if r.get('zone') != 'global':
            return False
        if tag == 'No extra card':
            return r['credit_card'] == 'not-required'
        if tag == 'No registration':
            return r['registration'] == 'not-required'
        return tag in r.get('discover', [])

    return sorted((r for r in rows if fresh(r) and matches(r)),
                  key=lambda r: (r.get('ends_on', '9999') if tag == 'Limited time' else '',
                                 r['name'].casefold()))


def collection_page(rows, slug):
    title, tag, intro = COLLECTIONS[slug]
    group = collection_rows(rows, tag)
    lines = ['---', f'title: "PerkScout · {title}"', f'description: "{intro}"',
             'type: index', 'date: 2026-12-30', '---', '', f'# {title}', '',
             '[PerkScout](../README.md) / [All collections](../README.md#browse-perks) · [All products](index.md)', '',
             intro, '']
    if not group:
        return '\n'.join(lines + ['No current offers. [Check pending reviews](../CATALOG.md#pending-review).', ''])
    if slug == 'china':
        for item in rows:
            if item['id'] == 'ant-maas-alipay-winter' and item['status'] == 'pending':
                lines += ['> **Alipay campaign · individual offers unconfirmed**',
                          f'> [Alipay AI 福利社 · 蚂蚁 MaaS](../CATALOG.md#{item["id"]}) · {item["allowance"]}',
                          f'> {item["eligibility"]}',
                          f'> [General rules]({item["sources"][0]}) · {item["notes"]}', '']
    if slug == 'invites':
        lines += ['[Personal invitation links and maintainer rewards](referrals.md)', '']
    lines += [f'**{len(group)} current** · Select a product for limits, billing and verification dates.', '',
              '| Product | What you get | Who qualifies |', '| --- | --- | --- |']
    for r in group:
        title = cell(r['name'])
        source = r.get('entry') or r['sources'][0]
        entry = f'**[{title}](../CATALOG.md#{r["id"]})**<br>[Official terms]({source})'
        reward = cell(r['allowance'])
        if r.get('ends_on') and 'Limited time' in r.get('discover', []):
            last = date.fromisoformat(r['ends_on']) - timedelta(days=1)
            label = 'Activate by' if r.get('deadline_type') == 'activation' else 'Through'
            reward += f'<br>**{label} {last:%d %b %Y}**'
        gate = cell(r['eligibility'])
        if 'subscription-perks' in r['categories']:
            gate = '**Paid plan** · ' + gate
        if r.get('steps') and hub_for(r):
            gate += f'<br>[Claim guide]({hub_for(r)}.md#guide-{r["id"]})'
        lines.append(f'| {entry} | {reward} | {gate} |')
    return '\n'.join(lines + ['', '[Back to collections](../README.md#browse-perks) · [Review policy](../CONTRIBUTING.md)', ''])


def render_home(rows):
    current = [r for r in rows if fresh(r) and r.get('zone') == 'global']
    by_id = {r['id']: r for r in current}
    counts = {k: len(collection_rows(rows, tag)) for k, (_, tag, _) in COLLECTIONS.items()}

    def links(keys):
        return ' · '.join(f'[{COLLECTIONS[k][0]}](products/{k}.md) ({counts[k]})'
                          for k in keys.split() if counts[k])

    lines = [
        '# PerkScout: Free APIs, AI Credits & Subscription Perks', '',
        'Find a benefit you qualify for, see what it costs and claim it from the provider.', '',
        ' **·** '.join(filter(None, ['[Browse perks](#browse-perks)', links('students startups oss china'),
                                   '[All products](products/index.md)'])), '',
    ]
    lines += ['## Browse perks', '', '| I want to… | Collections |', '| --- | --- |']
    for action, keys in NAVIGATION:
        if links(keys):
            lines.append(f'| {action} | {links(keys)} |')
    lines += ['', f'Global index · Current offers: **{len(current)}** · Providers: **{len({r["provider"] for r in current})}**', '',
              'Collections overlap. The [full catalog](CATALOG.md#browse) includes all regions, unclassified providers and past offers.', '']
    picks = [by_id[k] for k in ('google-cloud-welcome', 'codex-students', 'claude-oss',
                                 'you-signup', 'chatgpt-adobe-promo') if k in by_id]
    if picks:
        lines += ['## Start here', '', '| Offer | What you get | Eligibility |', '| --- | --- | --- |']
        for r in picks:
            target = f'products/{hub_for(r)}.md#guide-{r["id"]}' if r.get('steps') and hub_for(r) else f'CATALOG.md#{r["id"]}'
            lines.append(f'| **[{cell(r["name"])}]({target})** | {cell(r["allowance"])} | {cell(r["eligibility"])} |')
        lines.append('')
    urgent = collection_rows(rows, 'Limited time')
    urgent = [r for r in urgent if r.get('ends_on') and date.fromisoformat(r['ends_on']) <= date.today() + timedelta(days=14)]
    if urgent:
        lines += ['## Ending soon', '']
        for r in urgent:
            last = date.fromisoformat(r['ends_on']) - timedelta(days=1)
            lines.append(f'- **{last:%d %b %Y}** · {offer_link(r, "CATALOG.md")}')
        lines.append('')
    lines += ['## Browse by product', '', *product_grid(current), '',
              '[All products](products/index.md) · [Lenny’s Product Pass](products/lenny.md) · [Revolut](products/revolut.md) · [Personal referral disclosures](products/referrals.md)', '',
              '## Build a project', '',
              '[Model APIs](CATALOG.md#llm) · [Search](CATALOG.md#web-search) · [Fetch URLs](CATALOG.md#url-fetch) · [Scraping](CATALOG.md#web-scraping) · [Browsers](CATALOG.md#browser-infrastructure) · [Cloud credits](CATALOG.md#cloud-credits) · [All tasks](CATALOG.md#tasks)', '',
              'Check [billing conditions](CATALOG.md#browse-by-conditions) before running unattended jobs. A plan may require payment even when the API needs no additional card.', '']
    example = by_id.get('cloudflare-workers-ai')
    if example:
        lines += [f'**[Cloudflare Workers AI](CATALOG.md#cloudflare-workers-ai)** · {example["overage"]}', '']
    guides = [r for r in current if r.get('steps') and hub_for(r)]
    if guides:
        lines += ['<details><summary>Step-by-step claim guides</summary>', '']
        lines += [f'- [{r["name"]}](products/{hub_for(r)}.md#guide-{r["id"]})' for r in guides]
        lines += ['', '</details>', '']
    lines += ['<details><summary>Query the catalog with Python or JSON</summary>', '',
              '[Raw JSON](https://raw.githubusercontent.com/kostja94/perkscout/main/data/resources.json) · [Schema](CONTRIBUTING.md)', '',
              'Python 3.11+ from the repository root. The CLI shows current records by default. The raw data includes history. Use `--status all` to inspect `effective_status`.', '',
              '```sh', 'python scripts/build.py --query --category llm --credit-card not-required',
              'python scripts/build.py --query --provider Google --client "Antigravity CLI"',
              'python scripts/build.py --query --brand OpenAI', '```', '', '</details>', '',
              '[Suggest a correction](CONTRIBUTING.md) · [Pending reviews](CATALOG.md#pending-review) · [Audit](AUDIT.md) · [License](LICENSE) · [Icon credits](products/logos/sources.json)', '',
              '<details><summary>Legacy bookmarks and complete offer index</summary>', '']
    sections = {'browse': 'Browse', 'how-to-read-this-list': 'How to read this list', **CATEGORIES,
                'browse-by-conditions': 'Browse by conditions', 'offer-details': 'Offer details',
                'pending-review': 'Pending review', 'no-confirmed-free-offer': 'No confirmed free offer',
                'retired-offers': 'Retired offers'}
    for slug, title in sections.items():
        lines.append(f'- <a id="{slug}"></a>[{title}](CATALOG.md#{slug})')
    for slug, title, target in [('search-and-fetch-audit-coverage', 'Search and fetch audit coverage', 'AUDIT.md'),
                                ('contribute', 'Contribute', 'CONTRIBUTING.md'), ('license', 'License', 'LICENSE')]:
        lines.append(f'- <a id="{slug}"></a>[{title}]({target})')
    for row in sorted(rows, key=lambda r: r['name']):
        anchors = ''.join(f'<a id="{key}"></a>' for key in [row['id'], *row.get('aliases', [])])
        lines.append(f'- {anchors}{index_link(row, "CATALOG.md")}')
    lines += ['', '</details>', '']
    return '\n'.join(lines)


def render(rows):
    read_audit(rows)
    active = [r for r in rows if fresh(r)]
    pending = [r for r in rows if r['status'] in {'verified', 'pending'} and not fresh(r)]
    paid = [r for r in rows if r['status'] == 'not-free']
    retired = [r for r in rows if r['status'] == 'retired']
    out = ['---', 'title: PerkScout offer catalog', 'description: Browse developer offers and eligibility.',
           'type: index', 'date: 2026-11-06', '---', '', '# PerkScout offer catalog', '',
           '[Home](README.md) · [Offer data](data/resources.json) · [Search and fetch audit](AUDIT.md)', '',
           '## Browse', '']
    tasks = {k: v for k, v in CATEGORIES.items() if k not in ('subscription-perks', 'cloud-credits')}
    providers = sorted({r['provider'] for r in rows}, key=str.casefold)
    task_links = ' · '.join(f'[{title}](#{slug})' for slug, title in tasks.items())
    out += ['| By company and product | By tool or task |', '|---|---|',
            '| [Provider index](#providers) | [Task index](#tasks) |', '',
            '[Browse by conditions](#browse-by-conditions) · [Subscription perks](#subscription-perks) · [Cloud credits](#cloud-credits) · [Pending review](#pending-review) · [No confirmed free offer](#no-confirmed-free-offer) · [Retired](#retired-offers) · [Audit coverage](AUDIT.md)', '',
            'For agents: read [canonical JSON](data/resources.json) or run `python scripts/build.py --query --provider Google --client "Antigravity CLI"` for currently reviewed matches.', '',
            *discovery_index(rows),
            '## How to read this list', '',
            'Subscription perks require a paid plan. For bundled API credits, card requirements refer to the additional API account. Product credits are usable only as described in each offer. Free access and signup conditions are independent. Ongoing free access can still require registration, have rate limits, or restrict eligible regions. Unknown means not confirmed, not unrestricted.', '',
            'Verified means we checked official terms. We have not necessarily redeemed the offer. Entries leave current listings after their review window (up to 90 days) or on the first unavailable day, whichever comes first.', '',
            f'{len(active)} reviewed offers; {len(pending)} pending; {len(paid)} with no confirmed free offer; {len(retired)} retired. A provider may offer more than one distinct free route.', '']
    out += ['## Providers', '', '| Provider | Product | Offers and review status |', '|---|---|---|']
    for name in providers:
        group = [r for r in rows if r['provider'] == name]
        products = sorted({r['product'] for r in group}, key=str.casefold)
        for i, product in enumerate(products):
            matches = sorted((r for r in group if r['product'] == product), key=lambda r: r['name'])
            anchor = name.casefold().replace(' ', '-')
            provider_cell = f'<a id="provider-{anchor}"></a>{name}' if i == 0 else ''
            out.append(f'| {provider_cell} | {cell(product)} | ' + ' · '.join(index_link(r) for r in matches) + ' |')
    out += ['', '## Tasks', '', task_links, '']
    for slug, title in CATEGORIES.items():
        out += [f'## {title}', '']
        matches = sorted((r for r in rows if slug in r['categories']), key=lambda r: r['name'])
        out.extend(f'- {index_link(r)}' for r in matches)
        if not matches:
            out.append('No cataloged offers.')
        out.append('')
    out += ['## Browse by conditions', '', 'These views link to the same canonical offers; they do not maintain separate quotas.', '']
    filters = [('No registration', lambda r: r['registration'] == 'not-required'),
               ('No additional card required for this offer', lambda r: r['credit_card'] == 'not-required')]
    filters += [(label, lambda r, value=value: r['offer'] == value) for value, label in OFFERS.items() if value != 'none']
    for label, predicate in filters:
        links = ', '.join(offer_link(r) for r in active if predicate(r))
        out += [f'- **{label}:** {links or "No reviewed entries yet."}']
    out += ['', '## Offer details', '']

    def detail(r, pending=False):
        result = [f'<a id="{key}"></a>' for key in [r['id'], *r.get('aliases', [])]]
        result += ['', f'### {r["name"]}', '']
        if pending:
            expired = 'ends_on' in r and date.fromisoformat(r['ends_on']) <= date.today()
            label = {'not-free': 'No confirmed free offer — excluded from the free catalog.',
                     'retired': 'Retired — unavailable as a current API offer.'}.get(r['status'],
                     'Pending review — not a confirmed current free offer.')
            if expired and r.get('deadline_type'):
                label = 'Published window has passed. Pending review for any extension.'
            elif expired:
                label = f'Expired — unavailable since {r["ends_on"]}. Archived for reference.'
            result += [f'**{label}**', '']
            if 'report' in r:
                result += [f'[Community report]({r["report"]}) · Reward terms unverified.', '']
        elif 'referral' in r:
            result += [f'[My personal referral link and rewards for both sides](products/referrals.md#{r["id"]})', '']
        elif r.get('steps') and hub_for(r):
            result += [f'[Redemption guide](products/{hub_for(r)}.md#guide-{r["id"]})', '']
        elif 'pass_tier' in r and any(x['id'] == 'lenny-product-pass' for x in active):
            result += ['[How to redeem a partner code](products/lenny.md#guide-lenny-product-pass)', '']
        if 'ends_on' in r:
            if r.get('deadline_type') == 'activation':
                last = date.fromisoformat(r['ends_on']) - timedelta(days=1)
                result.append(f'- Activation deadline: {last}. Check your account for subscription expiry.')
            elif r.get('deadline_type') == 'review':
                result.append(f'- Recheck before listing from {r["ends_on"]}. Exact cutoff unspecified.')
            else:
                result.append(f'- First unavailable day: {r["ends_on"]}')
        for route, metering in r.get('routes', {}).items():
            result.append(f'- {route}: {metering}')
        if 'clients' in r:
            result.append('- Cataloged clients: ' + ', '.join(r['clients']))
        result += [f'- Reported allowance: {r["allowance"]}',
                   f'- Reported offer type: {OFFERS[r["offer"]]}',
                   f'- Registration: {CONDITIONS[r["registration"]]}; credit card: {CONDITIONS[r["credit_card"]]}.',
                   f'- Last verified: {r["checked_on"] or "Not verified"}.',
                   f'- Eligibility: {r["eligibility"]}', f'- Overage: {r["overage"]}',
                   f'- {"Referrer reward" if "referral" in r else "Notes"}: {r["notes"]}',
                   '- Official sources: ' + ', '.join(f'[Source {i}]({s})' for i, s in enumerate(r['sources'], 1)), '']
        return result

    for r in active:
        out += detail(r)
    out += ['## Pending review', '',
            'Earlier research claims are preserved here for follow-up, not presented as current recommendations. Some offers may have changed or ended. Provider names and URLs also require confirmation where noted.', '']
    for r in pending:
        out += detail(r, True)
    out += ['## No confirmed free offer', '',
            'Reviewed services without an established standing free offer. Account-specific promotions may differ. These are excluded from the free catalog.', '']
    for r in paid:
        out += detail(r, True)
    out += ['## Retired offers', '']
    for r in retired:
        out += detail(r, True)
    return '\n'.join(out)


def render_audit(rows, audit):
    out = ['---', 'title: Search and fetch audit', 'description: Review evidence for catalog candidates.',
           'type: index', f'date: {audit["audited_on"]}', '---', '', '# Search and fetch audit coverage', '',
           '[Home](README.md) · [Offer catalog](CATALOG.md)', '']
    out += [f'Catalog audit dated {audit["audited_on"]}: {len(audit["items"])} candidates from registry and awesome-ai-tools. Quotas are maintained only in the linked canonical offers; this coverage index records decisions for every candidate.', '',
            'Scope: public-web search, URL retrieval, scraping, browser infrastructure and adjacent site/enterprise retrieval. Consumer search apps are checked separately; a free website or local tool does not establish a hosted API grant.', '',
            '| Candidate | Canonical offer or review finding |', '|---|---|']
    by_id = {r['id']: r for r in rows}
    for item in audit['items']:
        if item['offer_ids']:
            finding = ', '.join(f'[{by_id[id]["name"]}](CATALOG.md#{id})' for id in item['offer_ids'])
        else:
            finding = f'{item["finding"]}: {item["note"]} [Official source]({item["sources"][0]})'
        out.append(f'| {cell(item["name"])} | {cell(finding)} |')
    out += ['', 'Machine-readable coverage: [data/search-audit.json](data/search-audit.json). Audit findings are based on public documentation; no account creation or authenticated calls were performed.', '']
    return '\n'.join(out)


def matches_brand(row, brand):
    if brand.casefold() == 'claude':
        brand = 'Anthropic'
    return brand.casefold() in (row['provider'].casefold(), row.get('beneficiary', '').casefold())


def hub_for(row):
    return HUBS.get(row['provider']) or HUBS.get(row.get('beneficiary'))


def render_directory(rows):
    groups = {}
    for row in rows:
        if fresh(row):
            for brand in {row['provider'], row.get('beneficiary', row['provider'])}:
                groups.setdefault(brand, []).append(row)
    out = ['---', 'title: PerkScout product directory', 'description: Find direct and bundled offers.',
           'type: index', 'date: 2026-12-30', '---', '', '# All products', '',
           '[Home](../README.md) · [Full catalog](../CATALOG.md) · [Bundles](lenny.md)', '',
           'Partner benefits appear under the membership and the receiving product. Each links to one offer.', '',
           '| Product | Current offers |', '|---|---|']
    for brand in sorted(groups, key=lambda b: LABELS.get(b, b).casefold()):
        name = LABELS.get(brand, brand)
        if brand in HUBS:
            name = f'[{name}]({HUBS[brand]}.md)'
        entries = sorted(groups[brand], key=lambda r: r['name'].casefold())
        links = [f'[{cell(r["name"])}](../CATALOG.md#{r["id"]})' +
                 (' via Product Pass' if r.get('pass_tier') else '') for r in entries]
        if brand == "Lenny's Newsletter":
            links = ['[Compare Annual and Insider](lenny.md)']
        out.append(f'| {cell(name)} | {" · ".join(links)} |')
    return '\n'.join(out + [''])


def render_referrals(rows):
    out = ['---', 'title: My referral codes', 'description: Rewards for you and the PerkScout maintainer.',
           'type: guide', 'date: 2026-12-30', '---', '', '# My referral codes', '',
           'These are my personal referral links. I maintain PerkScout and may earn rewards if you use them. '
           'Each offer also includes a direct link without my code.', '',
           '[All products](index.md) · [Home](../README.md)', '']
    for r in sorted(rows, key=lambda r: r['provider'].casefold()):
        if 'referral' not in r or not fresh(r):
            continue
        url = r['referral']
        code = url.rsplit('/', 1)[-1].rsplit('=', 1)[-1]
        out += [f'<a id="{r["id"]}"></a>', '', f'## {r["provider"]}', '',
                f'**Your reward** — {r["allowance"]}', '', f'**My reward** — {r["notes"]}', '',
                r['eligibility'], '',
                f'[My referral · {code}]({url}) · [Without my code]({r["sources"][0]}) · '
                f'[Terms and sources](../CATALOG.md#{r["id"]}) · Checked {r["checked_on"]}', '']
        out.extend(f'{i}. {step}' for i, step in enumerate(r.get('steps', []), 1))
        out.append('')
    for r in rows:
        if 'referral' in r and r['status'] == 'pending' and r.get('ends_on', '9999') > date.today().isoformat():
            out += [f'## {r["provider"]} (unconfirmed)', '', r['notes'], '',
                    f'[Check current terms]({r["sources"][0]})', '']
    return '\n'.join(out).rstrip() + '\n'


def render_hub(rows, brand):
    group = [r for r in rows if matches_brand(r, brand)]
    current = [r for r in group if fresh(r)]
    label = LABELS.get(brand, brand)
    icon = f'<img src="logos/{LOGOS[brand]}.svg" width="32" height="32" alt=""> ' if brand in LOGOS else ''
    out = ['---', f'title: {label} benefits', 'description: Current offers and redemption guides.',
           'type: index', 'date: 2026-12-30', '---', '', f'# {icon}{label} benefits', '',
           '[Home](../README.md) · [All products](index.md) · [Review queue](../CATALOG.md#pending-review)', '',
           f'**{len(current)} current offers** · Check eligibility and renewal terms before signing up.', '']
    if brand == 'OpenAI':
        out += ['Personal usage credits, API grants and workspace balances have separate limits. Check where the reward lands.', '']
    if brand == 'Google':
        out += ['For Google One, check your Google AI tier first. Search for Gemini Notebook (NotebookLM) and Google Flow below.', '']
    if brand == 'Cursor':
        out += ['Cursor plans now appear under Grok Build. Check legacy terms before switching. A plan change can be permanent.', '']
    sections = dict(SECTIONS)
    if brand == "Lenny's Newsletter":
        sections.update(both='Annual and Insider', insider='Insider only')
        counts = [sum(r.get('pass_tier') == tier for r in current) for tier in ('both', 'insider')]
        out[-2] = f'**{sum(counts)} current partner offers** · {counts[0]} on both plans · {counts[1]} Insider exclusives'
        out += ['Counts below exclude expired or unconfirmed offers even when they appear in advertised totals.', '']
        out += ['A listing does not reserve a code. Starting pass access or claiming a code generally ends refund eligibility. '
                '[Read the terms first](https://www.lennysproductpass.com/terms).', '']
    for key, title in sections.items():
        entries = [r for r in current if (r.get('pass_tier') if brand == "Lenny's Newsletter"
                   and 'pass_tier' in r else r.get('section', 'other')) == key]
        if not entries:
            continue
        if key in ('both', 'insider'):
            out += [f'## {title}', '', '| Product | Included benefit | Check before claiming |', '|---|---|---|']
            for r in sorted(entries, key=lambda x: x['beneficiary'].casefold()):
                link = '#guide-' if 'steps' in r else '../CATALOG.md#'
                out.append(f'| [{cell(r["beneficiary"])}]({link}{r["id"]}) | {cell(r["allowance"])} | {cell(r["notes"])} |')
            out.append('')
            continue
        out += [f'## {title}', '', '| Offer | Benefit | Eligibility |', '|---|---|---|']
        for r in entries:
            target = '#guide-' if 'steps' in r else '../CATALOG.md#'
            out.append(f'| [{cell(r["name"])}]({target}{r["id"]}) | {cell(r["allowance"])} | {cell(r["eligibility"])} |')
        out.append('')
    guides = [r for r in current if 'steps' in r]
    if guides:
        out += ['## Redemption guides', '']
    for r in guides:
        rid = r['id']
        out += [f'<a id="guide-{rid}"></a>', '', f'### {r["name"]}', '',
                f'[Official entry]({r["entry"]}) · [Terms and sources](../CATALOG.md#{rid}) · Reviewed {r["checked_on"]}', '',
                f'**{r["allowance"]}** {r["eligibility"]}', '']
        if 'walkthrough' in r:
            out += [f'[View the provider’s screenshots]({r["walkthrough"]})', '']
        out += [f'{i}. {step}' for i, step in enumerate(r['steps'], 1)]
        out += ['', f'**Before you continue** — {r["overage"]} {r["notes"]}', '']
    hidden = [r for r in group if not fresh(r) and
              ('ends_on' not in r or date.fromisoformat(r['ends_on']) > date.today())]
    if hidden:
        out += ['## Outside the current list', '']
        out += [f'- {index_link(r, "../CATALOG.md")}' for r in hidden]
        out.append('')
    archived = [r for r in group if r.get('pass_tier') and 'ends_on' in r
                and date.fromisoformat(r['ends_on']) <= date.today()]
    if archived:
        out += ['## Past partner offers', ''] + [f'- {index_link(r, "../CATALOG.md")}' for r in archived] + ['']
    return '\n'.join(out)


def site_snapshot(rows):
    """Export public, reviewed facts with a hard stop for each cached offer."""
    logos = {}
    for name, icon in LOGOS.items():
        svg = (ROOT / 'products' / 'logos' / (icon + '.svg')).read_bytes()
        logos[name] = 'data:image/svg+xml;base64,' + base64.b64encode(svg).decode()
    return dict(asOf=date.today().isoformat(), tasks=CATEGORIES, logos=logos,
                navigation=navigation_snapshot(), groups=DISCOVERY, rows=[dict(r, due=review_due(r).isoformat()) for r in rows
                                       if fresh(r) and r.get('zone') in ('global', 'china')])


def main():
    parser = argparse.ArgumentParser()
    mode = parser.add_mutually_exclusive_group()
    mode.add_argument('--check', action='store_true')
    mode.add_argument('--site', action='store_true', help='Print a static catalog.js snapshot')
    mode.add_argument('--query', action='store_true', help='Print current matching records as JSON')
    parser.add_argument('--id', help='Canonical offer ID or legacy alias')
    parser.add_argument('--provider')
    parser.add_argument('--brand', help='Include both direct and partner benefits')
    parser.add_argument('--product')
    parser.add_argument('--status', choices=('verified', 'pending', 'retired', 'not-free', 'all'))
    parser.add_argument('--client')
    parser.add_argument('--category', choices=CATEGORIES)
    parser.add_argument('--credit-card', choices=CONDITIONS)
    args = parser.parse_args()
    rows = json.loads((ROOT / 'data/resources.json').read_text(encoding='utf-8'))
    validate(rows)
    if args.site:
        print('window.PERKS = ' + json.dumps(site_snapshot(rows), separators=(',', ':')) + ';')
        return
    filters = {'provider': args.provider, 'credit_card': args.credit_card}
    if args.query:
        matches = [dict(r, effective_status=effective_status(r)) for r in rows
                   if (args.status == 'all' or effective_status(r) == (args.status or 'verified'))
                   and all(not value or r.get(key, '').casefold() == value.casefold() for key, value in filters.items())
                   and (not args.brand or matches_brand(r, args.brand))
                   and (not args.id or args.id in [r['id'], *r.get('aliases', [])])
                   and (not args.product or args.product.casefold() in
                        [name.casefold() for name in [r['product'], *r.get('routes', {})]])
                   and (not args.category or args.category in r['categories'])
                   and (not args.client or args.client.casefold() in [c.casefold() for c in r.get('clients', [])])]
        print(json.dumps(matches, indent=2))
        return
    if any((*filters.values(), args.brand, args.category, args.client, args.status, args.id, args.product)):
        parser.error('filters require --query')
    outputs = {'README.md': render_home(rows), 'CATALOG.md': render(rows),
               'products/index.md': render_directory(rows),
               'products/referrals.md': render_referrals(rows),
               'AUDIT.md': render_audit(rows, read_audit(rows))}
    for slug in COLLECTIONS:
        outputs[f'products/{slug}.md'] = collection_page(rows, slug)
    for brand, slug in HUBS.items():
        outputs[f'products/{slug}.md'] = render_hub(rows, brand)
    if args.check:
        report_reviews(rows)
    for filename, expected in outputs.items():
        target = ROOT / filename
        if args.check:
            if not target.is_file() or target.read_text(encoding='utf-8') != expected:
                sys.exit(f'{filename} is stale. Run python scripts/build.py and commit the result.')
        else:
            target.parent.mkdir(parents=True, exist_ok=True)
            target.write_text(expected, encoding='utf-8', newline='\n')
    print(f'Validated {len(rows)} offers and {len(outputs)} generated files.')


if __name__ == '__main__':
    main()
