---
title: Contributing to PerkScout
description: How to add, verify and maintain resource records without duplicating facts.
type: spec
date: 2026-11-06
updated: 2026-12-30
---

# Contributing to PerkScout

## Editorial scope and discovery

PerkScout helps people find AI and digital product benefits they can actually use. Keep small, usable benefits from widely used products discoverable. For lesser-known products, prioritize enough value to finish a project, run a useful service or cover several months of a paid plan. Consider eligibility, required spend and renewal cost before quoting a headline value. Referral compensation never affects ranking.

### Regions

Keep one global catalog. The default landing view highlights providers outside mainland China. Give mainland Chinese providers a dedicated **China Zone** with the same offer types and verification standards. Let readers opt into searching both. Keep public copy in English and preserve official Chinese names when useful.

Classify the provider using evidence about the entity operating the product. Record redemption markets separately. A US-only offer belongs under US eligibility even when the provider is based elsewhere. Language, founders, investors and domain names alone do not establish the operator. If the entity is unclear, keep the regional assignment under review and avoid a guessed placement.

### How readers can find an offer

Maintain navigation in `scripts/build.py`. Define each page once in `COLLECTIONS` and place its slug in one `NAVIGATION` group. The README and the static export share these groups. Derive region and signup requirements from the record fields. Keep time limits independent of audience and reward type. Run the navigation test before adding offers to a new category.

Use the optional `discover` list for overlapping collections defined in `scripts/build.py`. Assign `zone` as `global`, `china` or `unconfirmed`. Missing or unresolved placement stays in the full catalog and out of the regional views. Use one canonical ID per distinct entitlement. Link to it from every applicable view and count it once. Split offers when qualifying actions, balances or billing terms differ. For a shared balance, describe the pool once and link the eligible tools. Keep existing `offer` values until the schema, generator and tests change together.

| Reader entry | Inclusion rule |
| --- | --- |
| Sign-up bonuses | A new account triggers a grant. Separate the immediate amount from any extra reward after verification. |
| Free tiers | Distinguish standing access from allowances that reset. State the reset period and shared limits. |
| Bonus campaigns | A user earns credits, tokens or extra usage by completing a task. Identify the qualifying action. |
| Limited-time offers | Surface promotions with a documented campaign window alongside their underlying type. A trial lasting seven days after activation alone does not qualify. |
| Free trials | State what is unlocked, when the trial starts, how long it lasts and whether it renews automatically. |
| Discounts and promo codes | Show the price still payable, applicable plans, redemption code if public, and renewal price. Separate public coupons from personal referrals. |
| Referral rewards | Distinguish invitation-only access from codes or links that reward an inviter. Show both sides and qualifying actions. |
| Top-up bonuses | State the minimum payment and bonus separately. Keep paid triggers out of free sign-up results. |
| Membership and partner perks | Start with what the reader already owns. Identify the granting plan, partner product, eligible tier, market, activation and cancellation effects. Include device bundles. |
| Eligibility programs | Group by who qualifies and what proof or approval is required. Keep paid educational discounts visible as discounts. |

For example, an invitation that pays only after a new user completes a task belongs under referrals. Explain the task on the same offer. If the provider also sets a campaign deadline, include it in limited-time results. A separate unconditional welcome grant gets its own ID.

### Students and other eligible groups

Give **Student Deals**, **Startup Programs** and **Open Source** direct entry points. Student offers should distinguish a school email from enrollment verification. Record accepted domains, institutional or country restrictions, document checks, services such as SheerID or UNiDAYS, and GitHub Education eligibility only where documented. State renewal, re-verification and post-graduation terms when known. Never assume that an email address alone qualifies a student.

For startups, capture funding, age, investor or accelerator requirements and approval. For open source, specify whether maintainers, contributors or projects qualify. Group educators, researchers, nonprofits, creators, hackathon participants, beta testers, teams and other eligible communities under additional filters until individual collections are useful.

### Display and review

- Keep product and task browsing alongside reward type and eligibility. Feature current verified offers only. Keep unresolved, unavailable and historical records outside active results.
- Show the reward unit, required spend, market, registration and payment conditions, claim steps, official source and last check. Distinguish tokens, product credits, cash equivalents and discounts. Do not imply that an app balance funds API calls.
- Separate the claim deadline and time zone from post-claim expiry, recurring resets and editorial review dates. Ending Soon uses claim deadlines. Flag service shutdowns separately. New & Updated requires evidence of a launch or material change. A routine recheck does not count.
- For a no-card filter, require explicit evidence and disclose any prerequisite paid plan. Show whether exhaustion stops usage, causes throttling or permits charges. Leave unknown billing conditions visible.
- Additional ideas for evaluation include membership tier comparisons, claim guides and combinations of tools for a task. Any static preview should derive from the same catalog, retain stable detail links and apply freshness checks. Publishing remains a separate decision.

## Refresh the static site

The GitHub repository maintains the catalog. The separate Cloudflare Pages project is the deployment target for the static interface. Update classifications alongside the facts, then run the normal build, tests and consistency check below. Run `python scripts/build.py --site` from this repository and replace only the Site’s `dist/catalog.js` with its successful stdout. Keep the logo license alongside the snapshot. Do not hand-edit the export.

Preview both regions, a student filter, one offer link and an empty search. Verify the snapshot date and counts before deploying the verified dist directory to Cloudflare Pages. Visitors load the bundled data and offers drop out on their review or expiry date in UTC. A GitHub push alone does not refresh the deployment.

## Data and review contract

Use `pass_tier: both` for Product Pass offers open to Annual and Insider members, or `insider` for Insider exclusives. Record each partner once with its receiving brand in `beneficiary`. Compare the public offer cards with the individual deadlines before counting active products. Preserve missing or expired listings outside the current count. Keep local icon provenance in `products/logos/sources.json`.

The README links to dedicated GitHub collections. The generator builds these from `COLLECTIONS` and current records, with counts per view. Each entry links to the canonical catalog detail and provider. Empty collections stay off the home page.

Product pages under `products/` are generated. Use `beneficiary` for the brand receiving a partner offer and `section` for its placement. Query `--brand OpenAI` for direct and partner offers. Put the official starting URL in `entry`, ordered instructions in `steps` and a provider guide showing the real interface in `walkthrough` when available. Use only genuine screenshots cleared for publication. Keep private account screens out of the catalog. If no approved image exists, use text and official links. Do not generate step diagrams or alter the visible reward status. A `report` link is secondary evidence for pending items only. Never publish private invitation links. For time-sensitive offers set `review_days` to a shorter window such as 7. This controls freshness independently of redemption and usage deadlines.

Edit `data/resources.json`, the sole editable source of resource facts. Run `python scripts/build.py` and commit the data and changed generated pages. README.md is the landing page, CATALOG.md holds the offer details and AUDIT.md tracks candidate coverage. Run `python scripts/build.py --check` before opening a pull request. Python 3.11+ and the standard library are sufficient.

Each record describes one offer; a provider may have multiple distinct offers. Use a stable unique ID. Company, task and condition indexes link to the same detail anchor. Keep a shared quota or a single award with multiple benefits under one ID. Give independently claimable offers separate IDs. When merging a shared balance, keep former IDs in `aliases` for bookmarks and `--id` lookups. Put product-specific metering in `routes`, searchable with `--product`. Audit entries reference the canonical ID. Every record requires paired `provider` and `product` fields for the issuer and granting product. Optional `clients` list documented access routes. Use the public provider brand and product family. Queries return currently verified offers by default. Use `--status all` to include historical records and inspect `effective_status` for the freshness-adjusted state. Query filters combine with AND and use the same freshness check as the catalog. Assign any applicable categories: `web-search`, `web-scraping`, `llm`, `multimodal`, `embeddings`. Add new categories in the generator only when there are real entries.

Use `url-fetch` for known-URL retrieval, `browser-infrastructure` for hosted browser sessions, `site-search` for search over a customer's own index, and `web-data` for related metadata APIs. Never equate these with a general public-web search API. The candidate coverage index in `data/search-audit.json` stores only canonical offer IDs for listed resources; quota facts remain exclusively in `data/resources.json`. Candidates without an established API offer may instead carry a sourced review finding. Do not infer absence of a free tier from a failed page fetch.

Offer values: `ongoing` (a standing free service, still subject to limits), `recurring` (a resetting allowance), `trial` (a one-time grant or time-limited trial, including an advertised trial with unresolved terms marked pending), `application` (requires approval or a promotion), `discount` (a reduced price requiring payment), `none` (no free offer reported). Never label a service unlimited without explicit evidence. Self-hosting and open source do not imply free infrastructure.

Registration and credit-card fields independently use `required`, `not-required`, or `unknown`. Explain phone, identity, student, organization and regional requirements in eligibility. Do not infer card requirements from API-key or Cloud-project requirements. Record quotas, reset/expiry, shared balances and overage behavior separately.

Use official pricing, documentation or announcements in sources. Preserve conflicting claims as pending until resolved. `verified` means the core offer was reviewed in official material on checked_on, not that signup or an API call was tested; unknown conditions remain explicit. Pending records have checked_on null. Record the actual review date, never a future date or the date of a formatting change. Use optional `ends_on` (YYYY-MM-DD) for the first day an offer is unavailable according to an official source. Regeneration moves verified entries to pending review on that date or after the review window (90 days by default), whichever comes first. The daily workflow warns ahead of a review deadline and opens or updates a pull request for the generated pages when the generated catalog changes. Maintainers review and merge it. Enable GitHub Actions pull request creation in the repository settings.

Remove the personal link when its redemptions are exhausted. Keep the general offer subject to its own evidence and eligibility. One spent code does not establish that the campaign has ended. Only the maintainer may add personal invitations in the `referral` field. Keep a direct, non-referral URL first in `sources`. Record the reader's reward in `allowance`, the maintainer's reward in `notes` and the qualifying action in `eligibility`. Include caps and deadlines when published. Confirm that the invitation may be shared publicly. Mark unknown amounts explicitly. If the reader's benefit cannot be confirmed, keep the invitation pending.

Keep old offers as pending or retired when policy changes rather than losing context. Do not add affiliate links, secret keys, personal account states or local filesystem paths.

Use `not-free` for reviewed services with no confirmed standing free offer and `retired` for unavailable services; both require a review date and `offer: none`. They appear outside the free catalog. Use `pending` for unresolved evidence, including contradictory official grant amounts. Keep MCP, anonymous access and authenticated API grants as distinct records when conditions differ. A waived search-tool fee must explicitly disclose model token costs and billing eligibility.
