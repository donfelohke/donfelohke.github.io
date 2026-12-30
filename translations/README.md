# Translation system

The English–Kiswahili termbase and route dictionaries are maintained independently from published HTML.

- `glossary.en-sw.csv` is the controlled bilingual termbase.
- `route-register.csv` tracks source revisions, translation status, translator, editor and owner sign-off.
- `sw/*.json` contains structured route-level Kiswahili drafts, including shared header and navigation labels.
- `sw/README.md` defines publication and review requirements.
- `KISWAHILI-HUMAN-REVIEW-PACK.md` is the reviewer brief, route-by-route sign-off matrix and high-risk terminology checklist.
- `SOURCE-TO-TARGET-PARITY-AUDIT-2026-12-30.md` records verified source revisions, source inventory, confirmed parity gaps and release gates.
- `source-inventory.csv` records 988 English source units across all 13 routes; the corrected classification is 662 MAPPED_DRAFT, 249 LOCKED_TERM and 77 UNMAPPED. Locked terms are not translation coverage, and draft mappings are not editorial approvals.
- `../docs/TRANSLATION-AND-TERMINOLOGY-GOVERNANCE.md` is the editorial authority.

All 13 preview routes currently have `DRAFT` translations. English remains authoritative. A persistent draft-preview language toggle is enabled across all 13 preview routes. No Kiswahili route is approved for production publication, and no production `hreflang` should be enabled until content parity, fluent human review and owner sign-off are complete.

When source HTML changes, update its source revision in the route register and reconcile the matching JSON dictionary before considering translation parity.


## Current human-review status

All 13 route dictionaries include candidate metadata and shared-interface labels. The source-revision integrity checks pass for all 13 routes, but full source-to-target content parity is not yet demonstrated. See `SOURCE-TO-TARGET-PARITY-AUDIT-2026-12-30.md`. All 13 routes remain `DRAFT`. The named fluent Kenyan Kiswahili editor, review dates and owner sign-off have not yet been supplied. Use `KISWAHILI-HUMAN-REVIEW-PACK.md` to commission and record that review. Do not treat the preview toggle as production approval or publish Kiswahili content before all gates pass.


## Coverage integrity — 30 December 2026

The 155-unit owner release-gate gap was reconciled as 102 genuinely unmapped units plus 53 visible-text units that had been falsely labelled mapped despite unchanged English candidates and no exact glossary entries. Those 53 now have explicit glossary-backed locked-term dispositions; they are not counted as translated. Of the 102 originally unmapped units, 25 now have source-matched draft mappings and 77 remain unmapped. A further 44 source-equal rows (40 already-glossaried terms and four metadata lockups) were also reclassified correctly. Seven additional inaccurate mappings were corrected by locking exact WhatsApp/programme labels and splitting status/portfolio source fragments. See SOURCE-TO-TARGET-PARITY-AUDIT-2026-12-30.md for the full reconciliation. Never mark unchanged English prose as mapped merely to improve a coverage count.
