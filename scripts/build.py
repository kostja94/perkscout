"""Validate the canonical catalog and render its GitHub reading view."""
import argparse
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
              'developer-tools': 'Developer Tools'}
OFFERS = {'ongoing': 'Ongoing free access', 'recurring': 'Recurring allowance',
          'trial': 'One-time trial', 'application': 'Application / promotion', 'none': 'No free offer reported'}
CONDITIONS = {'required': 'Required', 'not-required': 'Not required', 'unknown': 'Unknown'}


def validate(rows):
    assert isinstance(rows, list) and rows, 'Catalog must be a nonempty array'
    ids = set()
    fields = {'id', 'name', 'categories', 'offer', 'allowance', 'registration',
              'credit_card', 'eligibility', 'overage', 'notes', 'sources', 'status', 'checked_on', 'provider', 'product'}
    for r in rows:
        assert set(r) - {'ends_on', 'clients', 'aliases', 'routes'} == fields, f'Unexpected fields: {r.get("id")}'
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
        if 'ends_on' in r:
            date.fromisoformat(r['ends_on'])
        if r['status'] == 'verified':
            assert r['checked_on'] and r['offer'] != 'none', 'Verified offer needs a date and free access'
        if r['status'] in {'not-free', 'retired'}:
            assert r['checked_on'] and r['offer'] == 'none', 'Excluded offers need a review date and no free offer'


def cell(s):
    return str(s).replace('|', '&#124;').replace('\n', ' ')


def review_due(r):
    due = date.fromisoformat(r['checked_on']) + timedelta(days=91)
    return min(due, date.fromisoformat(r['ends_on'])) if 'ends_on' in r else due


def fresh(r):
    return r['status'] == 'verified' and date.today() < review_due(r)


def report_reviews(rows):
    cutoff = date.today() + timedelta(days=30)
    for r in rows:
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
    return link


def effective_status(row):
    if row['status'] == 'verified' and not fresh(row):
        return 'pending'
    return row['status']


def index_link(row, page=''):
    labels = {'pending': 'pending review', 'not-free': 'no confirmed free offer', 'retired': 'retired'}
    label = labels.get(effective_status(row))
    return offer_link(row, page) + (f' ({label})' if label else '')


def render_home(rows):
    lines = ['---', 'title: PerkScout', 'description: Find developer benefits by provider, product or task.',
             'type: index', 'date: 2026-11-06', '---', '', '# PerkScout', '',
             'Find free APIs, subscription benefits and grants for developers. Each offer links to its eligibility rules, billing limits and official sources.', '',
             '| By company and product | By tool or task |', '|---|---|', '| [Browse providers and their products](CATALOG.md#providers) | [Browse tools by task](CATALOG.md#tasks) |', '',
             '[Filter by signup and billing conditions](CATALOG.md#browse-by-conditions).', '',
             '## For agents', '',
             'Read [the offer data](data/resources.json) or query current offers with Python 3.11+:', '',
             '```sh', 'python scripts/build.py --query --provider Google --client "Antigravity CLI"',
             'python scripts/build.py --query --category web-search --credit-card not-required', '```', '',
             'Client filters match documented routes only. See each offer for which benefit applies.', '',
             '[Pending review](CATALOG.md#pending-review) · [Search and fetch audit](AUDIT.md) · [Contributing](CONTRIBUTING.md) · [MIT license](LICENSE)', '',
             '<details>', '<summary>Links from earlier catalog editions</summary>', '']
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
            '## How to read this list', '',
            'Subscription perks require a paid plan. For bundled API credits, card requirements refer to the additional API account. Product credits are usable only as described in each offer. Free access and signup conditions are independent. Ongoing free access can still require registration, have rate limits, or restrict eligible regions. Unknown means not confirmed, not unrestricted.', '',
            'Verified means the core offer was reviewed in official material on the listed date; it does not mean we tested signup or API calls. When regenerated, entries move to pending review after 90 days or on a documented end date, whichever comes first. Credits from different providers are not directly comparable. Read the details before enabling billing or paid fallbacks.', '',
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
            label = {'not-free': 'No confirmed free offer — excluded from the free catalog.',
                     'retired': 'Retired — unavailable as a current API offer.'}.get(r['status'],
                     'Pending review — not a confirmed current free offer.')
            result += [f'**{label}**', '']
        for route, metering in r.get('routes', {}).items():
            result.append(f'- {route}: {metering}')
        if 'clients' in r:
            result.append('- Cataloged clients: ' + ', '.join(r['clients']))
        result += [f'- Reported allowance: {r["allowance"]}',
                   f'- Reported offer type: {OFFERS[r["offer"]]}',
                   f'- Registration: {CONDITIONS[r["registration"]]}; credit card: {CONDITIONS[r["credit_card"]]}.',
                   f'- Last verified: {r["checked_on"] or "Not verified"}.',
                   f'- Eligibility: {r["eligibility"]}', f'- Overage: {r["overage"]}',
                   f'- Notes: {r["notes"]}',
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


def main():
    parser = argparse.ArgumentParser()
    mode = parser.add_mutually_exclusive_group()
    mode.add_argument('--check', action='store_true')
    mode.add_argument('--query', action='store_true', help='Print current matching records as JSON')
    parser.add_argument('--id', help='Canonical offer ID or legacy alias')
    parser.add_argument('--provider')
    parser.add_argument('--product')
    parser.add_argument('--status', choices=('verified', 'pending', 'retired', 'not-free', 'all'))
    parser.add_argument('--client')
    parser.add_argument('--category', choices=CATEGORIES)
    parser.add_argument('--credit-card', choices=CONDITIONS)
    args = parser.parse_args()
    rows = json.loads((ROOT / 'data/resources.json').read_text(encoding='utf-8'))
    validate(rows)
    filters = {'provider': args.provider, 'credit_card': args.credit_card}
    if args.query:
        matches = [dict(r, effective_status=effective_status(r)) for r in rows
                   if (args.status == 'all' or effective_status(r) == (args.status or 'verified'))
                   and all(not value or r.get(key, '').casefold() == value.casefold() for key, value in filters.items())
                   and (not args.id or args.id in [r['id'], *r.get('aliases', [])])
                   and (not args.product or args.product.casefold() in
                        [name.casefold() for name in [r['product'], *r.get('routes', {})]])
                   and (not args.category or args.category in r['categories'])
                   and (not args.client or args.client.casefold() in [c.casefold() for c in r.get('clients', [])])]
        print(json.dumps(matches, indent=2))
        return
    if any((*filters.values(), args.category, args.client, args.status, args.id, args.product)):
        parser.error('filters require --query')
    outputs = {'README.md': render_home(rows), 'CATALOG.md': render(rows),
               'AUDIT.md': render_audit(rows, read_audit(rows))}
    if args.check:
        report_reviews(rows)
    for filename, expected in outputs.items():
        target = ROOT / filename
        if args.check:
            if not target.is_file() or target.read_text(encoding='utf-8') != expected:
                sys.exit(f'{filename} is stale. Run python scripts/build.py and commit the result.')
        else:
            target.write_text(expected, encoding='utf-8', newline='\n')
    print(f'Validated {len(rows)} offers and {len(outputs)} generated pages.')


if __name__ == '__main__':
    main()
