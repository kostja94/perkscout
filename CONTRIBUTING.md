---
title: Contributing to PerkScout
description: How to add, verify and maintain resource records without duplicating facts.
type: spec
date: 2026-11-06
---

# Contributing to PerkScout

Edit `data/resources.json`, the sole editable source of resource facts. Run `python scripts/build.py` and commit the data and changed generated pages. README.md is the landing page, CATALOG.md holds the offer details and AUDIT.md tracks candidate coverage. Run `python scripts/build.py --check` before opening a pull request. Python 3.11+ and the standard library are sufficient.

Each record describes one offer; a provider may have multiple distinct offers. Use a stable unique ID. Company, task and condition indexes link to the same detail anchor. Keep a shared quota or a single award with multiple benefits under one ID. Give independently claimable offers separate IDs. When merging a shared balance, keep former IDs in `aliases` for bookmarks and `--id` lookups. Put product-specific metering in `routes`, searchable with `--product`. Audit entries reference the canonical ID. Every record requires paired `provider` and `product` fields for the issuer and granting product. Optional `clients` list documented access routes. Use the public provider brand and product family. Queries return currently verified offers by default. Use `--status all` to include historical records and inspect `effective_status` for the freshness-adjusted state. Query filters combine with AND and use the same freshness check as the catalog. Assign any applicable categories: `web-search`, `web-scraping`, `llm`, `multimodal`, `embeddings`. Add new categories in the generator only when there are real entries.

Use `url-fetch` for known-URL retrieval, `browser-infrastructure` for hosted browser sessions, `site-search` for search over a customer's own index, and `web-data` for related metadata APIs. Never equate these with a general public-web search API. The candidate coverage index in `data/search-audit.json` stores only canonical offer IDs for listed resources; quota facts remain exclusively in `data/resources.json`. Candidates without an established API offer may instead carry a sourced review finding. Do not infer absence of a free tier from a failed page fetch.

Offer values: `ongoing` (a standing free service, still subject to limits), `recurring` (a resetting allowance), `trial` (a one-time grant or time-limited trial, including an advertised trial with unresolved terms marked pending), `application` (requires approval or a promotion), `none` (no free offer reported). Never label a service unlimited without explicit evidence. Self-hosting and open source do not imply free infrastructure.

Registration and credit-card fields independently use `required`, `not-required`, or `unknown`. Explain phone, identity, student, organization and regional requirements in eligibility. Do not infer card requirements from API-key or Cloud-project requirements. Record quotas, reset/expiry, shared balances and overage behavior separately.

Use official pricing, documentation or announcements in sources. Preserve conflicting claims as pending until resolved. `verified` means the core offer was reviewed in official material on checked_on, not that signup or an API call was tested; unknown conditions remain explicit. Pending records have checked_on null. Record the actual review date, never a future date or the date of a formatting change. Use optional `ends_on` (YYYY-MM-DD) for the first day an offer is unavailable according to an official source. Regeneration moves verified entries to pending review on that date or after 90 days, whichever comes first. The daily workflow warns within 30 days of a review deadline and opens or updates a pull request for the generated pages when the generated catalog changes. Maintainers review and merge it. Enable GitHub Actions pull request creation in the repository settings.

Keep old offers as pending or retired when policy changes rather than losing context. Do not add affiliate links, secret keys, personal account states or local filesystem paths. The project covers global providers including China; write descriptions in English and preserve the official Chinese name when useful.

Use `not-free` for reviewed services with no confirmed standing free offer and `retired` for unavailable services; both require a review date and `offer: none`. They appear outside the free catalog. Use `pending` for unresolved evidence, including contradictory official grant amounts. Keep MCP, anonymous access and authenticated API grants as distinct records when conditions differ. A waived search-tool fee must explicitly disclose model token costs and billing eligibility.
