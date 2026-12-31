# English–Kiswahili Source-to-Target Parity Audit

**Audit date:** 30 December 2026  
**Branch:** `feat/feloh-flagship-preview`  
**Scope:** All 13 preview routes, route dictionaries, route register, glossary, shared interface strings and translation publication controls.  
**Result:** Source-revision integrity passes. Full source-to-target parity is **NOT YET DEMONSTRATED**. All translations remain drafts.

## 1. Executive result

> **31 December 2026 current disposition:** The 988-row source inventory now records **733 MAPPED_DRAFT**, **255 LOCKED_TERM** and **0 UNMAPPED** units. The 77 units previously unmapped have been dispositioned: 71 machine-drafted Kiswahili candidates were added to their route dictionaries, and six proper names/tool titles were classified as locked glossary terms. The 71 new candidates remain unreviewed. This completes inventory disposition, not source-to-target semantic parity or production approval. The original 155-unit release-gate gap remains historically reconciled as 102 genuinely unmapped units plus 53 false-coverage visible-text units; the 31 December work has now closed the remaining 77 dispositions. Never count locked items as translated or drafts as approved.

| Control | Result | Meaning |
|---|---:|---|
| Route coverage | 13 / 13 | Every preview route has a Kiswahili JSON dictionary and route-register row. |
| Source revision integrity | 13 / 13 | Each dictionary and route-register source SHA matches the current English HTML Git blob SHA. |
| Shared metadata/accessibility keys | 13 / 13 | All dictionaries contain the eight required shared keys checked by the existing test. |
| Draft-state controls | 13 / 13 | All route dictionaries remain `DRAFT`; editor and owner approval remain pending. |
| Source-string-to-target-key mapping | 0 / 13 routes fully complete | All 988 inventoried units now have a disposition: 733 draft dictionary mappings and 255 locked terms; no `UNMAPPED` rows remain. However, source-order hints are not stable selectors, not every translatable attribute is inventoried, and the candidate Kiswahili remains unreviewed. |
| Human editorial review | 0 / 13 routes complete | No fluent Kenyan Kiswahili review or owner sign-off is recorded. |
| Runtime language implementation | Draft toggle implemented on 13 preview routes and 7 public pages + 404 | Shared persistent EN/SW draft-preview control loads route dictionaries and marks Kiswahili as draft; this does not authorize production publication. |
| Publication readiness | BLOCKED | Do not publish Kiswahili as approved production content or enable production `hreflang` until parity, fluent editorial review and owner sign-off pass. The preview-only draft toggle is enabled for testing. |

The existing test suite correctly protects source revisions, route coverage, shared keys, draft state and canonical glossary terms. Those controls are valuable, but they do not prove that every English source string has a corresponding target entry.

### 31 December 2026 execution update

The source inventory and route dictionaries were reconciled after the 30 December audit: 71 previously unmapped units now point to exact new Kiswahili draft keys, and six proper names/tool titles now have explicit glossary-backed locked dispositions. The inventory now has 733 mapped drafts, 255 locked terms and zero unmapped rows. The shared language switch has also been implemented across all seven public pages and the 404 page, in addition to the existing 13-route preview. These changes close structural inventory disposition and site-wide switching work only. They do not establish linguistic equivalence, complete translatable-attribute coverage, human editorial review or production approval.

## 2. Route inventory

The following preliminary counts were extracted from the current HTML body and JSON dictionaries. “Text nodes” are source-level text fragments containing letters; repeated fragments are counted separately. These counts are an inventory aid, **not a parity percentage**: one dictionary key may intentionally cover multiple HTML fragments, and dictionaries also contain metadata and shared-interface keys.

| Route | Source text nodes | Unique text fragments | Body aria-labels | Dictionary keys (excluding _meta) | Source SHA |
|---|---:|---:|---:|---:|---|
| Home | 99 | 22 | 16 | 103 | `1d5ab798324b4eb65034c35667bee1695fb94707` |
| Ecosystem | 53 | 16 | 3 | 54 | `ce1c8945c6cd5ad8bd6c9e70f79a4f471bf6e7cf` |
| Practices (legacy) | 40 | 17 | 2 | 42 | `8382b12aff5326357c5d65a5a133d2213793668d` |
| About | 41 | 5 | 11 | 45 | `aab84e0a23887237de59ad6367159a587f3fc739` |
| Work | 66 | 5 | 29 | 72 | `3d34ef5b7326da237bf0a84933192be0075fc113` |
| Research | 57 | 6 | 40 | 65 | `fbbf11f145e8b6f9cf435999d4e4445a94752474` |
| Contact | 44 | 9 | 8 | 48 | `5ff17df929fb17fdc781104a27c9b9f9285d5919` |
| Black-Afrika | 49 | 9 | 6 | 54 | `056a06ffb21da60bfee9575ad08cef8657bdcec7` |
| WARENA | 45 | 8 | 17 | 54 | `555118cfa39edb11d129da159f9a03e906911fb4` |
| GENJE | 50 | 8 | 1 | 52 | `92d24eac1fcccf1beee5eaae6322e58ca804f84d` |
| IKAI | 45 | 8 | 11 | 52 | `be0820663e13c3a0bcc0eb76f8f2d0ca16719e62` |
| NAKEBUSEN | 61 | 16 | 5 | 66 | `e6f2e7abf0d542b9174eca6f52bb761b0d12d2ed` |
| Visit | 46 | 8 | 6 | 50 | `ac2d0294355c73f0d93cd80cc0c188b9a203d713` |

The source hashes above match the current route-register entries and each dictionary's `_meta.source_revision`. Re-run the hash check whenever English source HTML changes.

## 3. First-pass source inventory

Created `translations/source-inventory.csv` with **988 source units across all 13 routes**. It records document titles, available meta/social descriptions, body text fragments and explicit `aria-label` values. Each row carries the exact source blob SHA and a route-scoped source-order identifier.

| Route | Inventory rows |
|---|---:|
| Home | 137 |
| Ecosystem | 72 |
| Practices (legacy) | 59 |
| About | 57 |
| Work | 100 |
| Research | 103 |
| Contact | 61 |
| Black-Afrika | 64 |
| WARENA | 70 |
| GENJE | 59 |
| IKAI | 64 |
| NAKEBUSEN | 82 |
| Visit | 60 |
| **Total** | **988** |

A corrected classification now links **733 / 988 source units** to route dictionary entries as MAPPED_DRAFT; **255 / 988** are explicitly classified as locked terms; and **0 / 988 remain UNMAPPED**. The 97 source-equal rows previously mislabelled as mapped were moved to LOCKED_TERM only where an exact glossary entry and preservation rule existed. This includes the 53 visible-text units in the original 155-unit owner release-gate gap, 40 further source-equal units already covered by locked glossary entries, and four unchanged metadata lockups. Seven further inaccurate mappings were corrected: WhatsApp-only labels and three canonical programme titles were locked, while their explanatory programme descriptions were mapped separately. On 31 December, 71 remaining source units received new machine-drafted dictionary entries and six proper names/tool titles received explicit glossary-backed locked-term dispositions. Portfolio and research status paragraphs remain split into label/body mappings. Locked items are not translations and do not increase Kiswahili coverage. All 13 routes now have zero UNMAPPED inventory rows; all candidates remain drafts.

These are **structural draft mappings, not translation approvals**. They do not prove that the Kiswahili value accurately translates the full English source string. A repeated source fragment can appear in more than one context; locked names intentionally have no translation target. The candidate text remains unreviewed. `UNMAPPED` is now zero in the inventory, but the first-pass extraction may still omit translatable attributes or visible source text not yet represented as inventory units.

| Route | Mapped draft | Locked terms | Unmapped |
|---|---:|---:|---:|
| Home | 100 | 37 | 0 |
| Ecosystem | 43 | 29 | 0 |
| Practices (legacy) | 37 | 22 | 0 |
| About | 41 | 16 | 0 |
| Work | 85 | 15 | 0 |
| Research | 83 | 20 | 0 |
| Contact | 45 | 16 | 0 |
| Black-Afrika | 45 | 19 | 0 |
| WARENA | 56 | 14 | 0 |
| GENJE | 45 | 14 | 0 |
| IKAI | 51 | 13 | 0 |
| NAKEBUSEN | 58 | 24 | 0 |
| Visit | 44 | 16 | 0 |
| **Total** | **733 mapped drafts** | **255 locked terms** | **0 unmapped** |

A new regression test checks that every `MAPPED_DRAFT` row points to an existing key and exactly matches that dictionary value; every `LOCKED_TERM` row has no target key/candidate and includes a disposition note; every unmapped row has no target key or candidate; and all dictionaries remain `DRAFT`. This guards data integrity; it does not validate translation meaning or linguistic quality.

The selector hints are source-order positions, not stable CSS selectors. Before runtime integration, replace or supplement them with stable element identifiers / translation keys. The extraction is a first-pass inventory and must be checked for any additional non-text attributes or computed accessible names that require separate treatment.

A new static test validates route coverage, source revision pinning, unique unit IDs, non-empty source text, allowed mapping states and exact dictionary-key/value integrity for each mapped draft row. It does not mark any translation as editor-approved.

## 4. What is covered by existing automated checks

The current `tests/test_preview.py` translation checks establish that:

- Exactly 13 route-register rows exist.
- Each route-register source SHA equals the Git blob SHA of its English HTML file.
- Each dictionary's source SHA equals the same current source SHA.
- Every route and dictionary remains in `DRAFT`.
- All dictionaries contain the shared navigation, header, identity, metadata and accessibility key set.
- Metadata title and description candidates meet the configured length limits.
- The glossary contains unique terms and protects canonical names, service labels, payment labels and place names.
- `Warna` is not accepted as a WARENA term.
- The commercial boundary remains a draft-review-required term.

These are revision and structure controls. They do not compare each source text node, metadata attribute or accessible name with a specific target key and approved target value.

## 5. Confirmed parity gaps

1. **Inventory disposition complete; source-to-element parity not yet proven:** 733 rows have structural draft links, 255 are explicitly classified as locked terms and no rows remain unmapped. The mapped rows are not yet a complete, stable source-element rendering specification, and the Kiswahili has not been editor-verified.
2. **First-pass extraction limits:** the inventory records visible text fragments, document title, selected metadata and explicit ARIA labels. It does not yet comprehensively inventory every link name, form/control name, image alternative, dynamically computed accessible name or other translatable attribute.
3. **Draft runtime implemented across public routes:** `preview/assets/site.js` provides the EN/SW draft switch on all 13 preview routes, and the shared inline runtime provides the same persistent control on the seven public pages plus 404. Both use the same language preference, load the route dictionary/source inventory where applicable, apply mapped draft text and metadata, and display an unapproved-draft notice. The runtime is a review aid, not production language parity; unmatched source text can remain English, and source-order selector hints are not stable DOM identifiers.
4. **Route-level keys are not proof of element coverage:** key counts and text-node counts are not directly comparable. They must not be presented as a completion percentage.
5. **Human quality remains unverified:** grammar, idiom, register, terminology, meaning equivalence and customer comprehension have not been reviewed by a fluent Kenyan Kiswahili editor.
6. **High-risk content needs dual review:** NAKEBUSEN service scope, prices, Eldoret location, availability, appointment confirmation, merchant identity, Till number and payment safeguards require editor and owner verification.

## 6. Required next implementation

Complete and harden the existing source inventory with one row per translatable source unit. Replace source-order selector hints with stable DOM identifiers or explicit key bindings, and extend the runtime renderer to every supported translatable attribute. At minimum maintain:

- Route and source file.
- Stable DOM selector or explicit source-unit identifier that remains valid when unrelated markup is inserted.
- Source attribute/type: visible text, document title, meta description, social metadata, accessible name, navigation label, link label or customer instruction.
- Exact English source string.
- Target dictionary key.
- Candidate Kiswahili string or an explicit locked-term / not-applicable reason.
- Status: `MAPPED_DRAFT`, `LOCKED_TERM`, `MISSING_TARGET`, `EDITOR_REVIEW`, `APPROVED` or `OWNER_REVIEW`.
- Reviewer, review date and notes where applicable.

Then add deterministic validation that fails on:
- A translatable source unit with no target key.
- A target key referenced by the inventory but absent from the route dictionary.
- An empty target value.
- A source string changed without an inventory/dictionary update.
- A missing or stale route source revision.
- A missing metadata or accessible-name unit.
- A changed protected service, price, merchant, Till, phone or appointment safeguard.

Do not silently classify an English sentence as a locked term. Lock only proper names, approved brand signatures, service labels, identifiers and other explicitly approved terminology.

## 7. Editorial and release gates

| Gate | Current state | Required evidence |
|---|---|---|
| Source revision integrity | PASS | Automated SHA comparison |
| Route dictionary presence | PASS | 13 route files and register rows |
| Shared key structure | PASS | Automated key assertions |
| Full source inventory and mapping | NOT COMPLETE | Source-unit register with deterministic mapping |
| Missing/empty target validation | NOT COMPLETE | Automated tests over the inventory and dictionaries |
| Fluent Kenyan Kiswahili review | PENDING | Named reviewer, route-by-route decisions and review date |
| WARENA technical terminology review | PENDING | Technical editor sign-off |
| NAKEBUSEN high-risk review | PENDING | Editor and owner verification of commercial instructions |
| Owner terminology/sign-off | PENDING | Recorded owner approval |
| Runtime language switch and translated rendering | IMPLEMENTED AS DRAFT PREVIEW | Shared persistent control across 13 preview routes and seven public pages plus 404; browser acceptance must pass; all translations remain DRAFT |
| Kiswahili metadata and `hreflang` publication | BLOCKED | All preceding gates passed |

## 8. Release decision

**Do not publish Kiswahili as approved production content yet.** The persistent switch is now available as an explicitly labelled draft preview across public and preview routes; it may set the document language to `sw-KE` only while the draft notice is visible. Keep English authoritative for production, do not enable production `hreflang` or claim parity, and do not remove the draft label until fluent Kenyan Kiswahili review, owner approval and browser acceptance are complete.

This audit records what has been verified and what remains unproven. It does not certify translation completeness or linguistic quality.


## 9. False-coverage and lock-term reconciliation — 30 December 2026

### Why the owner’s 155-unit gap differed from the raw UNMAPPED count

The initial raw status count understated the gap because 53 visible-text rows had been marked MAPPED_DRAFT while candidate_sw was byte-for-byte identical to the English source, with no exact glossary term establishing that the English string was intentionally retained. These were not Kiswahili translations. The 155-unit release-gate set is therefore 102 UNMAPPED rows plus those 53 false-coverage rows.

### Corrective disposition

- Added exact glossary entries and preservation rules for language codes, public identity identifiers, published KES prices, official repository names, canonical triad/programme labels, the MAVERIK tool name and brand lockups.
- Corrected the The Black Pearl termbase entry: the earlier literal candidate Lulu Nyeusi is not approved. The English public epithet remains locked until a separately approved Kiswahili rendering exists.
- Reclassified all 97 source-equal MAPPED_DRAFT rows as LOCKED_TERM (53 visible-text units in the 155-gap reconciliation, 40 rows already covered by exact locked terms, and four unchanged metadata lockups). Cleared target keys and candidate translations on those rows.
- At the 30 December baseline, the corrected 988-row inventory was 662 MAPPED_DRAFT, 249 LOCKED_TERM, and 77 UNMAPPED. On 31 December, 71 of the remaining units were mapped to new DRAFT dictionary values and six proper names/tool titles were classified as glossary-backed LOCKED_TERM entries. The current inventory is 733 MAPPED_DRAFT, 255 LOCKED_TERM and 0 UNMAPPED.

### Coverage accounting rule

A source unit is not translation coverage merely because a dictionary key exists or a candidate has been copied into the inventory. A MAPPED_DRAFT candidate must differ from the English source where translation is required, point to an existing route dictionary key, and match that dictionary value exactly. An unchanged source string is LOCKED_TERM only when the exact term has a controlled glossary entry and a clear preservation rule; otherwise it remains UNMAPPED. Neither locked terms nor draft mappings count as editorial approval.

No UNMAPPED units remain in the 988-row inventory. The 71 new machine-drafted values and six locked-term dispositions still require context and glossary review. No route is parity-complete: all 13 route dictionaries remain DRAFT; fluent Kenyan Kiswahili review and owner sign-off are still pending.
