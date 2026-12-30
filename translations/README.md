# Translation system

The English–Kiswahili termbase and route dictionaries are maintained independently from published HTML.

- `glossary.en-sw.csv` is the controlled bilingual termbase.
- `route-register.csv` tracks source revisions, translation status, translator, editor and owner sign-off.
- `sw/*.json` contains structured route-level Kiswahili drafts, including shared header and navigation labels.
- `sw/README.md` defines publication and review requirements.
- `../docs/TRANSLATION-AND-TERMINOLOGY-GOVERNANCE.md` is the editorial authority.

All 13 preview routes currently have `DRAFT` translations. English remains authoritative. No Kiswahili route is approved for publication, and no language switch or `hreflang` should be enabled until content parity, fluent human review and owner sign-off are complete.

When source HTML changes, update its source revision in the route register and reconcile the matching JSON dictionary before considering translation parity.
