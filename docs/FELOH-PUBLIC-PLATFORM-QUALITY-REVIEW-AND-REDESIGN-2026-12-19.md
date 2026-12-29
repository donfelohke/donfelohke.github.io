# FELOH Public Platform — Quality Review, Research Integration & Redesign

**Date:** 19 December 2026
**Repository:** donfelohke/donfelohke.github.io
**Working branch:** content/authoritative-audience-architecture-2026-12-19
**Review scope:** merged homepage PRs #260–#263, open PR #264, current published homepage, current feature-branch source, specialist research records and public web standards.
**Status:** Implemented on the PR branch. Static site validation, Pages PR validation and the dependency-free regression suite passed on head da8d47895ccc74fa0eeaa9959cd317cba0f5f81f. Rendered browser, keyboard, screen-reader and task-based human review remain outstanding. No merge or deployment is claimed.

## 1. PR reconciliation

At review time, PR #264 is the only open PR. PRs #260, #261, #262 and #263 are merged into main and are inherited by the feature branch's base. The earlier closed-but-unmerged PRs #253 and #249 are historical proposals, not active pending changes; their useful constraints are retained where already reconciled into current canonical service and platform records.

| PR | Disposition | Retained contribution |
|---|---|---|
| #260 | Merged | FELOH public-platform architecture, three-practice system, editorial and ecosystem model |
| #261 | Merged | AMOLED visual direction, distinct visual contexts, responsive navigation experiment |
| #262 | Merged | Customer conversion, communication routes, audience pathways |
| #263 | Merged | Floating identity/call header and footer as the deeper navigation directory; no persistent bottom dock |
| #264 | Open | Current integration branch; no public deployment until reviewed and merged |

The current feature branch is the single integration surface. No duplicate PR or parallel feature branch was created.

## 2. Before / after design decision

### Before this quality pass

The page already had the right broad architecture and a direct NAKEBUSEN service module. It nevertheless had five weaknesses:

1. The hero described the ecosystem but did not give the visitor a concise thesis connecting the practices.
2. The loc-care services were clear, but visitors had to infer which service matched their starting point.
3. The customer journey ended with a step called Care whose description actually described appointment confirmation; the process label and action were out of sequence.
4. The research section described methods and pointed mainly to repository roots, but did not show concrete, inspectable research artefacts.
5. The closing CTA was generic and did not preserve the two principal journeys.

### After this pass

- The hero names the actual practices and carries the line **Beauty is the angle. Greatness is the pursuit.**
- A short service-fit guide distinguishes existing loc maintenance, established Sisterlocs retie and artificial loc installation.
- The customer sequence now ends with **Confirm**, not Care, and explicitly distinguishes payment from appointment confirmation.
- Four selected research records link directly to specialist documents and display their actual maturity and non-completion caveats.
- The closing section presents two distinct next steps: loc-care services/prices and research/projects.

The goal is not maximum content density. It is a faster first decision with deeper evidence one level down.

## 3. Content and research integration

The selected records were read from the specialist repositories before their summaries were written.

| Record | Source authority | Public maturity | What the homepage says—and does not say |
|---|---|---|---|
| The Land Before Kenya, master synthesis (11 Dec 2026) | [FELOH Corpus](https://github.com/donfelohke/Black-Afrika/blob/main/docs/THE-LAND-BEFORE-KENYA-MASTER-SYNTHESIS-2026-12-11.md) | Research / working framework | Reconstructs histories, peoples, technologies, trade and institutions in the lands now called Kenya within wider African and Indian Ocean systems. Not a completed or singular history. |
| WARENA XR and Spatial Computing update (14 Dec 2026) | [WARENA](https://github.com/donfelohke/WARENA-Digital-Digital-Digital/blob/main/docs/research/WARENA-XR-SPATIAL-COMPUTING-AND-RSI-UPDATE-2026-12-14.md) | Research / architecture update | Separates OpenXR, Linux runtime, graphics, device and RSI responsibilities. No device qualification, benchmark or deployment is claimed. |
| GENJE Movement Notation and Interoperability (24 Nov 2026) | [GENJE](https://github.com/donfelohke/GENJE-Digital-Natives/blob/main/docs/GENJE-MOVEMENT-NOTATION-AND-INTEROPERABILITY-VALIDATION-2026-11-24.md) | Research / proposed validation protocol | Preserves differences between choreography, notation, observation, sensing, animation and event timelines. No parser, converter, notation corpus or round-trip benchmark is claimed. |
| IKAI Mirror M1 Engineering Validation (18 Nov 2026) | [IKAI](https://github.com/donfelohke/IKAI-Reflective-Computing/blob/main/docs/IKAI-MIRROR-M1-ENGINEERING-VALIDATION-2026-11-18.md) | Research / proposed engineering plan | Physical reflection is primary; digital information is secondary; sensing is optional. No hardware has been selected, assembled or qualified. |

These are examples, not a claim that the site contains every research programme. Each specialist repository remains the source of truth. The NAKEBUSEN hybrid-access research remains a proposal and does not change the published three-service catalogue or authorise a new branch, marketplace or self-service salon.

## 4. Visual system and contrast

The visual system is intentionally not one flat dark theme with three recoloured cards:

- **FELOH / editorial:** near-black and warm ivory, restrained jade, serif display type and system sans reading type.
- **NAKEBUSEN / Grace:** warm carbon, clay and pearl; quieter, tactile and service-focused.
- **WARENA / Grit:** deep forest and jade; technical, structured and restrained.
- **GENJE / Glory:** deep plum and iris; expressive and performance-oriented.
- **IKAI / research:** cyan is reserved for research/system context.
- **FELOH Corpus / governance:** ochre marks archival and evidence context.

Token-pair calculations for principal text/background combinations:

| Text | Background | Contrast |
|---|---|---:|
| #F3F0E7 | #050706 | 17.73:1 |
| #C4CFC6 | #050706 | 12.59:1 |
| #E5B995 | #211914 (Grace) | 9.64:1 |
| #B8DCC0 | #101C16 (Grit) | 11.70:1 |
| #D8BFF6 | #21172B (Glory) | 10.39:1 |
| #F0D3B9 | #17130F (NAKEBUSEN) | 12.96:1 |
| #D7B77F | #090E0B (Corpus) | 10.16:1 |
| #A9DCE1 | #090E0B (IKAI) | 12.98:1 |

These are source-token calculations against specified base colours, not a certification of every rendered gradient, hover, focus or translucent state. Final browser testing must sample actual rendered foreground/background pairs. WCAG 2.2 AA requires 4.5:1 for normal text and 3:1 for large text; the page must also preserve focus visibility, reflow and keyboard access.

## 5. Navigation and conversion comparison

| Option | Strength | Failure mode | Decision |
|---|---|---|---|
| Persistent bottom dock | Fast access to several destinations | Competes with mobile content, overlaps viewport and duplicates footer | Rejected |
| Full desktop-style nav in mobile header | Familiar | Crowds identity and contact at narrow widths | Rejected |
| Sticky identity + direct call + NAKEBUSEN route | Protects the highest-value customer action and brand orientation | Must remain compact and correctly labelled | Retained |
| Footer directory | Provides deep destinations after content discovery | Too late as the only route to primary conversion | Retained as complement, not replacement for hero/header CTAs |
| Contextual section links | Keeps each audience on its own task | Requires descriptive link labels | Retained |

The top bar carries identity, call and the NAKEBUSEN destination. The hero and service section carry the customer action. The footer carries the deeper directory. No persistent bottom dock is used.

## 6. External standards and research

- **Google Search Central — title links:** search titles can be derived from the document title, visible heading, prominent content and Open Graph metadata. The page keeps these aligned and descriptive. [Documentation](https://developers.google.com/search/docs/appearance/title-link)
- **Google Search Essentials:** prioritise helpful, reliable, people-first content, descriptive headings and crawlable links; no ranking guarantee is implied. [Documentation](https://developers.google.com/search/docs/essentials)
- **W3C WCAG 2.2:** contrast, resize, focus, target size and reflow must be checked as rendered behaviour, not inferred from source tokens alone. [Standard](https://www.w3.org/TR/WCAG22/)
- **Kenya ODPC — rights of data subjects:** people have rights to be informed, access, object, correct and seek deletion of false or misleading personal data. The page avoids introducing forms, analytics or customer databases without a documented purpose and review. [ODPC](https://www.odpc.go.ke/rights-of-a-data-subject/index.html)
- **ODPC MSME guidance (2025):** a meaningful privacy notice should explain what data is collected, why, who collects it, retention, sharing and how people can exercise their rights. The footer disclosure is a concise contact notice, not a substitute for a full processing notice if direct collection or retention expands. [Guidance PDF](https://www.odpc.go.ke/wp-content/uploads/2025/11/ODPC-%E2%80%93-Guidance-Note-on-Processing-by-MSMEs.pdf)

No LocalBusiness address, opening hours, review score or booking schema is added: the exact shop entrance and operating hours have not been verified, and the business does not offer automated booking.

## 7. Known limits and release gates

Not claimed as complete:

- Full-site Kiswahili translation and human review.
- Real browser screenshots at mobile and desktop widths.
- 320 CSS-pixel reflow and 200%/400% zoom.
- Keyboard-only and screen-reader task testing.
- Rendered contrast sampling on every contextual surface, gradient and focus state.
- Live link verification for phone, WhatsApp, email and map.
- Owner-approved real work photography and publication consent.
- A full privacy notice covering actual message retention and processing practices.
- Visitor task testing with customers and non-customer audiences.

Do not fill these gaps with invented testimonials, metrics, hours, certifications, entrance directions, availability, customer imagery or product-release claims.

## 8. Decision

The strongest version is a **two-speed editorial service platform**: the visitor can find loc-care prices and contact immediately, or explore FELOH's deeper body of work with evidence and maturity visible. More sections, motion or abstract brand copy would not improve it. The next improvements after this pass should come from bilingual review, real-world task testing and verified evidence—not decorative complexity.

**Branch-only implementation.** PR #264 remains open. No merge, main-branch mutation or production deployment is authorised by this review.

## 9. Reconciliation review — current main vs PR #264 (19 December 2026)

The repository was rechecked against the actual default branch and open pull request. At review start, `main` was `d798ece5fd74c18e751a5868ebd77ac8d14ab527`; PR #264 was open, mergeable, 33 commits ahead and 0 behind. The proposed branch is not the live site. The main README still exposed a Till number and merchant name that the proposed public page intentionally withheld pending verification. That stale instruction is a release-blocking documentation inconsistency and is removed from the proposed README; public payment identifiers remain omitted until the owner verifies the exact current payment instructions.

The navigation source was also stale: it described a full set of primary navigation links and a customer journey ending in “Care”, while the proposed rendered structure uses a compact identity/call/NAKEBUSEN top bar, contextual in-page links and a grouped footer, with the customer journey ending in “Confirm”. The navigation specification is revised to match the implementation and the earlier comparison.

### Research updates informing the next acceptance pass

- WCAG 2.2 Reflow requires ordinary vertically scrolling content to remain usable without two-dimensional scrolling at 320 CSS px; this is also the relevant 400% zoom test. [W3C Understanding Reflow](https://www.w3.org/WAI/WCAG22/Understanding/reflow)
- WCAG 2.2 Target Size (Minimum) sets 24 × 24 CSS px subject to defined exceptions. The site's 44px footer targets are a useful margin, but every interactive target still needs measurement. [W3C Understanding Target Size](https://www.w3.org/WAI/WCAG22/Understanding/target-size-minimum)
- WCAG language criteria require the page's default language to be determinable and language changes within passages to be marked appropriately. A full Kiswahili edition requires human review; a toggle alone does not make copy bilingual. [W3C Language of Page](https://www.w3.org/WAI/WCAG22/Understanding/language-of-page)
- Google's title-link guidance recommends concise, descriptive titles and alignment between page title and the page's visible purpose. It does not promise rankings. [Google Search Central](https://developers.google.com/search/docs/appearance/title-link)
- ODPC's 2025 MSME guidance emphasises identifying personal data processed, purposes, storage, access and retention. A static page without analytics still links to external communication providers and should not imply that contact data is never processed. [ODPC Guidance Note](https://www.odpc.go.ke/wp-content/uploads/2025/11/ODPC-%E2%80%93-Guidance-Note-on-Processing-by-MSMEs.pdf)

### Acceptance status

Source-level regression and static validation passed on the previously recorded PR head. This reconciliation changes documentation and therefore requires the new head's CI to run again. It does not establish rendered visual QA, keyboard/screen-reader acceptance, live link verification, human Kiswahili review or production deployment. See the updated compare-and-contrast record for the complete acceptance list.
