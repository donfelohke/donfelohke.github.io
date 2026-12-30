# Translation system

The English–Kiswahili termbase and route dictionaries are maintained independently from published HTML.

- `glossary.en-sw.csv` is the controlled bilingual termbase.
- `route-register.csv` tracks source revisions, translation status, translator, editor and owner sign-off.
- `sw/*.json` contains structured route-level Kiswahili drafts, including shared header and navigation labels.
- `sw/README.md` defines publication and review requirements.
- `KISWAHILI-HUMAN-REVIEW-PACK.md` is the reviewer brief, route-by-route sign-off matrix and high-risk terminology checklist.
- `../docs/TRANSLATION-AND-TERMINOLOGY-GOVERNANCE.md` is the editorial authority.

All 13 preview routes currently have `DRAFT` translations. English remains authoritative. No Kiswahili route is approved for publication, and no language switch or `hreflang` should be enabled until content parity, fluent human review and owner sign-off are complete.

When source HTML changes, update its source revision in the route register and reconcile the matching JSON dictionary before considering translation parity.


## Current human-review status

All 13 route dictionaries include candidate metadata and shared-interface labels. The source-to-target content parity audit is still in progress; all 13 routes remain `DRAFT`. The named fluent Kenyan Kiswahili editor, review dates and owner sign-off have not yet been supplied. Use `KISWAHILI-HUMAN-REVIEW-PACK.md` to commission and record that review. Do not enable the language switch or publish Kiswahili content before all gates pass.
