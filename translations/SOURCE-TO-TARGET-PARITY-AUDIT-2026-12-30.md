# English–Kiswahili Source-to-Target Parity Audit

**Audit date:** 30 December 2026  
**Branch:** `feat/feloh-flagship-preview`  
**Scope:** All 13 preview routes, route dictionaries, route register, glossary, shared interface strings and translation publication controls.  
**Result:** Source-revision integrity passes. Full source-to-target parity is **NOT YET DEMONSTRATED**. All translations remain drafts.

## 1. Executive result

> **Count reconciliation required:** The current GitHub branch snapshot in `translations/source-inventory.csv` records 139 `UNMAPPED` rows. The latest owner release-gate instruction states that **155 source units remain unmapped**. The 16-unit difference has not been reconciled in the branch. Do not report 139 as the current release-gate count, do not force-map units to make the totals agree, and do not mark bilingual parity complete until each affected source unit is reconciled against the English source and route dictionary.


| Control | Result | Meaning |
|---|---:|---|
| Route coverage | 13 / 13 | Every preview route has a Kiswahili JSON dictionary and route-register row. |
| Source revision integrity | 13 / 13 | Each dictionary and route-register source SHA matches the current English HTML Git blob SHA. |
| Shared metadata/accessibility keys | 13 / 13 | All dictionaries contain the eight required shared keys checked by the existing test. |
| Draft-state controls | 13 / 13 | All route dictionaries remain `DRAFT`; editor and owner approval remain pending. |
| Source-string-to-target-key mapping | 0 / 13 routes fully complete | A source-unit inventory exists, but 139 units remain unmapped; mappings are drafts, source-order hints are not stable selectors, and full attribute coverage is not demonstrated. |
| Human editorial review | 0 / 13 routes complete | No fluent Kenyan Kiswahili review or owner sign-off is recorded. |
| Runtime language implementation | Preview-only toggle implemented on 13 / 13 routes | A persistent EN/SW draft-preview toggle loads route dictionaries and marks Kiswahili as draft; this does not authorize production publication. |
| Publication readiness | BLOCKED | Do not publish Kiswahili as approved production content or enable production `hreflang` until parity, fluent editorial review and owner sign-off pass. The preview-only draft toggle is enabled for testing. |

The existing test suite correctly protects source revisions, route coverage, shared keys, draft state and canonical glossary terms. Those controls are valuable, but they do not prove that every English source string has a corresponding target entry.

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
| NAKEBUSEN | 61 | 16 | 5 | 66 | `e73c5f4cdd59b132cdafdf275055145930e5f0a6` |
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

A first explicit mapping pass now links **709 / 988 source units** to existing dictionary entries; **139 / 988 remain UNMAPPED**. A further **140 / 988** are explicitly classified as locked terms that must remain unchanged. Mapped rows are marked `MAPPED_DRAFT`, and their candidate values are copied from the relevant route dictionary. The pass covers shared navigation, header labels, metadata, selected accessible names and route-level content where the source-to-key relationship is clear. The homepage now has no unmapped inventory rows; its newly mapped candidates remain drafts.

These are **structural draft mappings, not translation approvals**. They do not prove that the Kiswahili value accurately translates the full English source string. A repeated source fragment can appear in more than one context, and some brand/accessible names have no corresponding key. The candidate text remains unreviewed. `UNMAPPED` means no explicit source-unit-to-key link has yet been recorded; it does not mean the dictionary has no possible translation.

| Route | Mapped draft | Locked terms | Unmapped |
|---|---:|---:|
| Home | 112 | 25 | 0 |
| Ecosystem | 53 | 16 | 3 |
| Practices (legacy) | 40 | 17 | 2 |
| About | 41 | 5 | 11 |
| Work | 66 | 5 | 29 |
| Research | 57 | 6 | 40 |
| Contact | 44 | 9 | 8 |
| Black-Afrika | 49 | 9 | 6 |
| WARENA | 45 | 8 | 17 |
| GENJE | 50 | 8 | 1 |
| IKAI | 45 | 8 | 11 |
| NAKEBUSEN | 61 | 16 | 5 |
| Visit | 46 | 8 | 6 |
| **Total** | **709 mapped** | **140 locked** | **139 unmapped** |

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

1. **Partial source-to-key mapping only:** 709 rows have structural draft links, 140 are explicitly classified as locked terms and 139 remain unmapped. The mapped rows are not yet a complete, source-element-level rendering specification, and the Kiswahili has not been editor-verified.
2. **First-pass extraction limits:** the inventory records visible text fragments, document title, selected metadata and explicit ARIA labels. It does not yet comprehensively inventory every link name, form/control name, image alternative, dynamically computed accessible name or other translatable attribute.
3. **Partial runtime draft consumer:** `preview/assets/site.js` implements a preview-only EN/SW switch on all 13 routes. It loads the route dictionary and source inventory, applies mapped draft text/metadata/accessible-name entries, persists the selected preview language in local storage and displays an unapproved-draft notice. It deliberately does not claim full translation: unmapped units remain English, and the source-order selector hints are not stable DOM identifiers. The switch is a review aid, not production language parity.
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
| Runtime language switch and translated rendering | NOT IMPLEMENTED | Separate implementation and browser acceptance after approval |
| Kiswahili metadata and `hreflang` publication | BLOCKED | All preceding gates passed |

## 8. Release decision

**Do not publish Kiswahili yet.** Keep English as the authoritative preview language and retain the current informational “SW · IN REVIEW” indicator. Do not add `lang="sw-KE"` routes, alternate-language links or a functioning switch until source mapping, editor review, owner approval and browser acceptance are complete.

This audit records what has been verified and what remains unproven. It does not certify translation completeness or linguistic quality.
