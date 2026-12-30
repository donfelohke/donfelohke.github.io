# FELOH English–Kiswahili Translation & Terminology Governance

**Status:** Translation infrastructure established; candidate Kiswahili terms require human editorial review.  
**Scope:** FELOH flagship preview, all 13 routes, NAKEBUSEN customer information, institutional descriptions, research and technical content.  
**Working languages:** English (source) and Kiswahili (target).  
**Publication rule:** No Kiswahili route is considered approved or complete until its translation is reviewed and signed off.

## 1. Source-of-truth structure

- `translations/glossary.en-sw.csv` — maintained bilingual termbase with definitions, usage rules and review status.
- `translations/README.md` — workflow, file conventions and review protocol.
- `docs/TRANSLATION-AND-TERMINOLOGY-GOVERNANCE.md` — this policy and decision record.
- `translations/sw/` — structured route-level Kiswahili drafts, including shared header and navigation labels; these remain unpublished until route parity and human review are approved.

English source copy remains authoritative until a translation has been approved. Do not translate by independently rewriting each page.

## 2. Canonical terminology rules

1. Preserve FELOH, F3L0H, NAKEBUSEN, WARENA, GENJE, GENJEness, IKAI, Black-Afrika, Gallery and FELOH Corpus as exact names.
2. Preserve WARENA uppercase for the acronym/system layer. Never use “Warna”.
3. Keep the Grace / Grit / Glory expression labels distinct from the five institutions. Explain them; do not replace them with newly invented Kiswahili pillar names.
4. Preserve official service names, KES prices, telephone numbers, map URLs, merchant name and Till number exactly.
5. Only NAKEBUSEN transacts. This boundary must remain explicit in every context where commercial activity is described.
6. An enquiry is not an appointment. Payment does not confirm an appointment. Availability, home visits, opening hours and entrance details must not be invented.
7. Keep technical names and acronyms where translation would reduce precision. Translate the explanation around them.
8. Do not translate culturally specific terms, Turkana word forms or coined FELOH language as if a dictionary equivalence were established. Mark uncertain language and seek validation.

## 3. Editorial style

- Write natural, contemporary, clear Kenyan Kiswahili. Avoid word-for-word English syntax.
- Address the reader directly and respectfully. Use consistent second-person forms; avoid switching register within a route.
- Preserve the founder's first-person voice: “I” statements remain first person. Do not turn the founder into a third-person biography.
- Prefer concrete verbs and clear instructions over abstract slogans.
- Keep headlines concise; preserve meaning before rhythm or rhyme.
- Avoid inflated luxury, generic corporate language and claims unsupported by the source.
- Preserve the distinction between completed work, active work, research, proposal, experiment and aspiration.
- Use standard Kiswahili orthography and punctuation; retain brand capitalization and code/technical spelling.
- For NAKEBUSEN, customer comprehension and payment/appointment safeguards take precedence over stylistic flourish.

## 4. Termbase status values

- `LOCKED_PROPER_NAME`, `LOCKED_BRAND_SIGNATURE`, `LOCKED_CANONICAL_LABEL`, `LOCKED_TECHNICAL_TERM`, `LOCKED_SERVICE_LABEL`, `LOCKED_PAYMENT_LABEL`, `LOCKED_PAYMENT_DETAIL`, `LOCKED_PLACE_NAME`, `LOCKED_LANGUAGE_LABEL`: preserve exactly.
- `DRAFT_REVIEW_REQUIRED`: candidate only; do not present as approved. A fluent editor must confirm or replace it in context.
- `APPROVED`: use only after recorded human editorial sign-off.
- `REJECTED`: retain the record and rationale to prevent repeated use.

Do not promote a candidate by inference or because it appears in several files.

## 5. Translation workflow

1. Freeze and identify the English source revision for each route.
2. Extract visible copy, metadata, accessible names, form labels, navigation, error/success messages and customer instructions.
3. Resolve terminology against the glossary before translating sentences.
4. Translate by meaning and audience, not literal word substitution.
5. Record source text, Kiswahili text, route, source revision, translator, reviewer, status and date.
6. Conduct a bilingual accuracy pass against the English source.
7. Conduct a separate naturalness, register and orthography pass by a fluent Kiswahili editor.
8. Verify high-risk commercial facts independently: prices, service scope, appointment boundaries, payment steps, merchant and Till.
9. Test the language toggle, document `lang`, accessible names, page titles, descriptions, links and responsive layouts.
10. Publish Kiswahili only when the complete route has approved status. Do not expose a partially translated page as complete.

## 6. Translation record schema

Every translated unit should carry:
- stable key;
- route and content location;
- exact English source;
- Kiswahili translation;
- glossary terms used;
- translation status;
- source commit/revision;
- translator and human reviewer;
- review date and notes.

Recommended statuses: `NOT_STARTED`, `DRAFT`, `EDITOR_REVIEW`, `OWNER_REVIEW`, `APPROVED`, `REJECTED`.

## 7. QA and release gates

- All 13 routes accounted for; no untranslated visible text hidden behind a language toggle.
- No mixed-language navigation, headings, metadata or accessible labels.
- Kiswahili language metadata is correct on the translated version.
- Every glossary term is consistent, or a documented exception exists.
- Payment and appointment safeguards preserve the English meaning exactly.
- Links, phone numbers, prices, merchant and Till remain unchanged.
- Human editor sign-off recorded for every route.
- Owner sign-off recorded for brand terminology and high-risk customer copy.

Automated tests can detect missing keys and inconsistent terms; they cannot certify linguistic quality.

## 8. Decision log

- English remains the source language for this preview until a route is approved.
- The glossary is a living controlled vocabulary, not a claim that every candidate translation is authoritative.
- Proper names and coined terminology remain unchanged.
- Kiswahili copy will be added route by route only after terminology reconciliation and human review.


## 9. Current implementation status — 30 December 2026

All 13 preview routes have structured Kiswahili drafts. The route register pins each draft to the current English source blob revision. Shared header labels are represented in every route dictionary; obsolete mobile-menu labels have been removed. The dictionaries and glossary remain review-required drafts, not publication-ready translations.

The preview header displays English as active and Kiswahili as in editorial review. This is a status indicator, not a language switch. Do not enable a switch or `hreflang` until the dictionaries are reconciled against all rendered content, a fluent editor signs off every route, and the owner approves the commercial and canonical terminology.


## 10. Metadata and accessibility parity — 30 December 2026

All 13 route dictionaries now include candidate Kiswahili values for page title, meta description, Open Graph title/description, Twitter title/description, shared header tools and the Call action's accessible name. The homepage and NAKEBUSEN/Visit dictionaries also include the revised conversion and booking-path copy.

This is a structured metadata and shared-interface tranche, not proof that every visible source string has been reconciled. The route register records `parity_audit=IN_PROGRESS` in each dictionary until a complete source-to-target inventory has been checked. Every route remains `DRAFT`; a fluent editor and owner sign-off remain mandatory. The language status in the preview remains informational, not a switch.


## 9. Coverage integrity and locked-term disposition

- Never classify a source unit as MAPPED_DRAFT when its candidate is merely copied unchanged from English. Identical English/Kiswahili strings are not translation coverage.
- An unchanged source unit may be classified LOCKED_TERM only when the exact source string has an explicit glossary entry with a locked status and a preservation rule. Record the exact term in the inventory note; clear target_key and candidate_sw.
- If an unchanged string is not an approved proper name, brand signature, technical identifier, service label, payment detail, language code or canonical label, leave it UNMAPPED until translated or explicitly adjudicated.
- Do not create composite locked terms by inference. Add an exact glossary entry only when the combined string is a real canonical lockup, repository identifier or programme label; otherwise translate the surrounding descriptive words.
- A locked term is a valid terminology disposition, not a translated sentence. Neither LOCKED_TERM nor MAPPED_DRAFT constitutes editorial approval or route parity sign-off.

- When English markup splits one semantic block into multiple source text nodes, map each node to a translation of that exact fragment. Do not assign a whole-paragraph translation to a label node or leave the remaining body fragment in English. If a whole-element replacement is required, record an explicit group mapping and implement/test that group as one unit; never count duplicated full-paragraph replacements as separate coverage.
