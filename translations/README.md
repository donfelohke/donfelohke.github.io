# Translation resources

This directory maintains the FELOH English–Kiswahili translation system.

## Files

- `glossary.en-sw.csv` — controlled bilingual termbase. Each candidate has a definition, usage rule and status.
- `sw/` — approved route-level Kiswahili files will live here after editorial review.

## Current state

The termbase is seeded. Candidate Kiswahili equivalents are explicitly marked `DRAFT_REVIEW_REQUIRED`; they are not approved public copy. Locked names, service labels, payment labels and place names must remain exact.

Read [Translation and Terminology Governance](../docs/TRANSLATION-AND-TERMINOLOGY-GOVERNANCE.md) before translating or editing the termbase.

## Change control

- Add a new term before using it repeatedly in page copy.
- Update the definition and usage rule when a term changes.
- Never silently overwrite a reviewed term; record the decision and rationale.
- Keep proper nouns, service names, prices, payment identifiers and technical acronyms stable.
- A fluent Kiswahili editor must approve candidate equivalents in context.
- Do not publish partial route translations or expose a language toggle until parity and review gates are complete.
