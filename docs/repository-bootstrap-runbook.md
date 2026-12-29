# GitHub Portfolio Operations Runbook

**Status:** Current operations runbook · 29 December 2026  
**Canonical inventory:** [Repository identity and canonical reference policy](https://github.com/donfelohke/Black-Afrika/blob/main/docs/REPOSITORY-IDENTITY-AND-CANONICAL-REFERENCE-POLICY-2026-12-29.md)

> The former repository-bootstrap procedure is retired. All eight canonical first-party repositories already exist. Do not follow historical create-repository instructions or create replacement repositories.

## 1. Canonical operating model

The portfolio consists only of these eight first-party repositories:

- [donfelohke](https://github.com/donfelohke/donfelohke) — F3L0H profile and authorship.
- [donfelohke.github.io](https://github.com/donfelohke/donfelohke.github.io) — FELOH public platform.
- [Black-Afrika](https://github.com/donfelohke/Black-Afrika) — FELOH Corpus and governance.
- [NAKEBUSEN-The-Black-Pearl](https://github.com/donfelohke/NAKEBUSEN-The-Black-Pearl) — NAKEBUSEN commercial authority.
- [WARENA-Digital](https://github.com/donfelohke/WARENA-Digital) — WARENA engineering.
- [GENJE-Digital-Natives](https://github.com/donfelohke/GENJE-Digital-Natives) — GENJE creative practice.
- [IKAI-Reflective-Computing](https://github.com/donfelohke/IKAI-Reflective-Computing) — IKAI research.
- [Gallery](https://github.com/donfelohke/Gallery) — provenance and publication governance.

Project names are valid display identities, not alternate GitHub repository slugs. Use the exact canonical slug in every current link, badge, workflow, script, metadata record and integration. Historical identifiers may appear only in clearly labelled historical/provenance notes.

## 2. Authority boundaries

- NAKEBUSEN owns service names, published prices, customer safeguards and commercial transactions.
- WARENA owns engineering and infrastructure records.
- GENJE owns creative-practice and authorship records.
- IKAI owns research records and maturity statements.
- FELOH Corpus owns shared identity, terminology, governance, evidence standards and cross-project policy.
- Gallery owns asset rights, consent, provenance and publication approval.
- The profile introduces the author and routes to specialist sources.
- The website controls public presentation and links, not specialist facts.

**ONLY NAKEBUSEN TRANSACTS.** WARENA capability, GENJE correspondence and research participation do not imply a second storefront or payment route.

## 3. Safe change procedure

1. Identify the authoritative repository before editing a claim.
2. Fetch the current default-branch file and current blob SHA.
3. Make the smallest coherent change; preserve dated history and evidence.
4. Update dependent copies only as summaries, with links to the authority.
5. Check all changed internal and cross-repository links.
6. Run the repository's actual tests and workflows.
7. Review the resulting commit and workflow state.
8. For website releases, verify the published Pages URL and rendered experience separately.
9. Record unresolved human checks; do not claim they passed.

Never write multiple changes to the same file concurrently. Never bypass branch protection or force-push as a routine reconciliation method.

## 4. Security, privacy and permissions

- Use least privilege and repository-scoped GitHub App access.
- Keep credentials, customer records, private client images, payment records and production secrets out of Git.
- Preserve upstream copyright and licence notices.
- Do not add analytics, remote fonts/CDNs, tracking, forms or customer databases without a documented purpose, data-flow and retention review and explicit owner approval.
- IKAI remains non-diagnostic and non-surveillant: no face identification, covert monitoring, person scoring or hidden profiling.

## 5. Metadata and repository settings review

Repository descriptions, topics, visibility, licence settings, default branch, Actions permissions, branch rules and Pages configuration must be inspected in GitHub settings/API. A README, metadata proposal or successful workflow does not prove those settings are configured. Record each observed value and date. Do not report a setting as changed unless the write operation and resulting state are confirmed.

## 6. Website release gates

- Static HTML/CSS validation and regression tests pass.
- All seven page routes, local assets, sitemap and canonical metadata are included in the Pages artifact.
- Internal anchors and external repository destinations resolve.
- Pages deployment workflow succeeds for the exact main commit.
- The published URL serves that commit's content.
- Mobile, desktop, keyboard, reduced-motion, language and accessibility checks are completed and recorded.
- No unsupported claims, stale prices, stale repository URLs or unauthorised media appear.

A successful CI run is not a substitute for live-site, browser or human accessibility review.

## 7. Current execution checkpoint

- Eight canonical repositories: observed to exist.
- Eight README identity declarations: reconciled and merged.
- Shared canonical repository identity policy and metadata standard: published in Black-Afrika.
- Website repository plan: replaced with the current eight-repository inventory.
- This runbook: replaced with current operations guidance.
- Remaining: exhaustive code/documentation/workflow/link sweep across all eight repositories; confirm CI/link-integrity and Pages states; inspect settings; complete browser/device verification.

Update this checkpoint only with observed evidence, including repository, branch, commit, workflow run and verification result.