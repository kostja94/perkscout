# PerkScout maintenance

Read [the editorial and review rules](CONTRIBUTING.md) before classifying or changing offers. They define the intended navigation, regional treatment and evidence requirements.

## Handoff

- Muse discovers offers and performs the first check. Ask for the official URL, observed terms, review date, proposed change and unresolved conditions. Treat any supplied status or JSON as a proposal.
- Skydive handles authorized interface work and passes along evidence from the existing conversation when needed. Keep private exports, personal account details, secrets and local paths out of the repository.
- Codex compares proposals with the current main branch, checks IDs, aliases and partner benefits, independently verifies the official terms and owns repository edits and validation. Report evidence gaps separately. Never refresh review dates from a report alone.
- The maintainer decides disputed scope and publication. A documentation request does not authorize reclassifying records, publishing a site or deploying changes.

## Resume work

Check the current data and generator before assuming a proposed view exists. For an offer update, edit only `data/resources.json` for facts. Regenerate with `python scripts/build.py`. Never hand-edit README.md, CATALOG.md, AUDIT.md or generated product pages. Keep the audit as evidence and the README as navigation.

Run `python -m unittest discover -s tests` and `python scripts/build.py --check` before committing. Review the diff and verify links. Report accepted changes, unresolved claims and publication status separately.
