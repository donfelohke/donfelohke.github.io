# FELOH Public Platform — Current Main vs Proposed Release

**Review date:** 19 December 2026  
**Repository:** `donfelohke/donfelohke.github.io`  
**Default branch:** `main`  
**Proposed branch:** `content/authoritative-audience-architecture-2026-12-19`  
**Proposed integration:** [PR #264](https://github.com/donfelohke/donfelohke.github.io/pull/264)  
**Main baseline:** `d798ece5fd74c18e751a5868ebd77ac8d14ab527`  
**Proposed head at review start:** `c48630ee51b965e3187e2892f7e0c9cf0932e5a9`

## 1. Executive decision

The proposed page is stronger than the current main page because it resolves the central information-architecture conflict: FELOH is the author and connecting identity, while NAKEBUSEN remains the clear commercial destination and the only transaction practice. The improved version does not force a loc-care customer to understand the entire ecosystem before finding services, prices and contact. It also gives researchers, technologists, creatives and partners a deeper route into the work.

**Recommendation:** retain the proposed two-speed architecture and its restrained top-bar/footer relationship. Do not add a persistent bottom dock or another full navigation layer. Finish the release gates, then integrate the reviewed branch into main. A merge is not a substitute for browser QA, and no accessibility conformance or conversion uplift should be claimed without evidence.

## 2. Side-by-side comparison

| Dimension | Current `main` | Proposed #264 | Assessment |
|---|---|---|---|
| Public identity | FELOH with three practices | FELOH author identity made explicit | Stronger authorship and role clarity |
| Hero | Brand statement and broad loc-services / everything-else actions | Clearer practice explanation and a concise thesis | Proposed is more explanatory without losing the brand line |
| Customer conversion | Loc-care route exists but is less immediately decision-ready | Service-fit guidance, fixed prices and explicit enquiry-to-confirmation sequence | Proposed reduces customer uncertainty |
| NAKEBUSEN boundary | Commercial practice is distinct | Explicitly the only transaction interface; payment is not booking | Retain |
| WARENA | Engineering practice and digital foundation | Same, with capability boundaries and research maturity stated | Retain |
| GENJE | Creative expression | Same, with research / proposed work distinguished from implementation | Retain |
| Research | Broad editorial route, few concrete artefacts | Four named, linked research records with caveats | Material improvement in inspectability |
| Project directory | Curated repository list | Same, with authority and maturity explanation | Retain; keep list secondary to first decisions |
| Ecosystem | Corpus, IKAI and Gallery explained | Same, with stronger source-of-authority language | Retain |
| Contact hierarchy | Direct call, NAKEBUSEN route, broader email | Call remains the primary persistent commercial action; WhatsApp remains the alternative | Strong |
| Navigation | Compact header and section/footer navigation | Compact identity + call + NAKEBUSEN route, contextual links, grouped footer | Retain; no duplicate dock |
| Visual language | AMOLED black, context colour systems | More differentiated content surfaces, research cards and touch-target corrections | Proposed is more coherent; rendered testing still required |
| Privacy | Static page, no analytics scripts | More accurate explanation of contact-channel processing and privacy terms | Proposed is more defensible |
| Payment disclosure | README contains a Till number and merchant name | Public page and updated project README omit payment identifiers pending verification | Proposed avoids stale or unverified payment instructions |
| Language | English-led | English-led | Still incomplete: full Kiswahili edition and human review remain required |
| Validation | Prior source checks | Expanded regression tests and static validation | Source checks are not visual or assistive-technology acceptance |

## 3. Navigation alternatives

| Pattern | Benefit | Cost / failure mode | Decision |
|---|---|---|---|
| Persistent bottom dock | Repeated access to several destinations | Consumes mobile viewport, can obscure content, duplicates footer and creates a second competing navigation system | Reject |
| Full multi-item sticky header | Makes every section visible at once | Crowds the header at narrow widths; competes with call and commercial route | Reject |
| Compact identity + call + NAKEBUSEN route | Protects authorship and the highest-value customer action | Must stay compact, labelled and usable at zoom | Retain |
| In-page contextual links | Gives each audience the next action relevant to its current context | Requires meaningful link text and valid destinations | Retain |
| Grouped footer directory | Supports deep browsing after the visitor has context | Cannot be the only route to conversion | Retain as complement |

The navigation system should be understood as a hierarchy, not a list of equal links:
1. **Persistent top bar:** FELOH identity; direct NAKEBUSEN call; NAKEBUSEN destination.
2. **Hero:** immediate loc-care route and secondary discovery route.
3. **Contextual body links:** the next useful step for the section's audience.
4. **Service module:** prices, scope, enquiry, agreement and confirmation.
5. **Footer:** grouped discovery, practices, participation and contact directory.

Do not add a floating bottom navigation merely to make the page feel more app-like. The site is an editorial service platform, not an application shell.

## 4. Copy and content decisions

- Keep **F3L0H 🇰🇪 · @donfelohke · #HisGenjeness** as public identity; use the legal/full name sparingly.
- Preserve **GRACE = NAKEBUSEN; GRIT = WARENA; GLORY = GENJE**.
- Preserve **GENJE ZA WARENA** and **THE BLACK PEARL** as expressive identity, but explain what each practice actually does in plain language.
- Retain the hero thesis **“Beauty is the angle. Greatness is the pursuit.”** where it supports rather than replaces the direct explanation.
- Keep NAKEBUSEN's promise **“Beautiful Roots. Considered Loc Care.”**
- Keep the three approved public prices: Retouch & Styling KES 700; Sisterlocs Retie KES 1,500; Artificial Locs Installation KES 3,500 (mid-back, materials included).
- Use the journey **Discover → Enquire → Agree → Confirm**. Payment is not appointment confirmation.
- Keep braiding on demand only; do not make nails or other extras headline offers.
- Do not add unverified opening hours, a precise shop entrance, reviews, testimonials, credentials, availability or outcome metrics.
- Do not display a Till number or merchant name until the owner has explicitly verified that public instruction and the commercial source of truth agrees.

## 5. Research and evidence integration

The proposed homepage gives a sample of work rather than pretending to be a complete research catalogue:

| Public record | Specialist authority | Correct public maturity | Required restraint |
|---|---|---|---|
| The Land Before Kenya | [FELOH Corpus](https://github.com/donfelohke/feloh-corpus/blob/main/docs/THE-LAND-BEFORE-KENYA-MASTER-SYNTHESIS-2026-12-11.md) | Research / working framework | Not a completed or singular history |
| WARENA XR & Spatial Computing | [WARENA](https://github.com/donfelohke/WARENA/blob/main/docs/research/WARENA-XR-SPATIAL-COMPUTING-AND-RSI-UPDATE-2026-12-14.md) | Research / architecture update | No device qualification, benchmark or deployment claimed |
| GENJE Movement Notation & Interoperability | [GENJE](https://github.com/donfelohke/Genje/blob/main/docs/GENJE-MOVEMENT-NOTATION-AND-INTEROPERABILITY-VALIDATION-2026-11-24.md) | Research / proposed validation | No parser, converter, notation corpus or round-trip benchmark claimed |
| IKAI Mirror M1 | [IKAI](https://github.com/donfelohke/Ikai/blob/main/docs/IKAI-MIRROR-M1-ENGINEERING-VALIDATION-2026-11-18.md) | Research / proposed engineering plan | No hardware selected, assembled or qualified |

This is a curated selection, not the whole research portfolio. Specialist repositories remain authoritative. The public page should not copy a specialist source's status into a stronger claim than the source supports.

## 6. Design system assessment

The context-specific visual grammar is worth retaining:
- FELOH/editorial: near-black, warm ivory, restrained jade.
- NAKEBUSEN/Grace: warm carbon, clay and pearl.
- WARENA/Grit: forest and jade, structured technical surfaces.
- GENJE/Glory: plum and iris, expressive accents.
- IKAI/research: cyan, used sparingly for research context.
- FELOH Corpus/governance: ochre and archival cues.

The design should use colour to distinguish context, not to imply different product maturity or priority. Display serif typography can carry identity; sans-serif body copy should carry instructions, prices and service details. Monospace is best reserved for labels, metadata and technical status—not long reading passages.

The contrast figures recorded in the quality review are calculations from source tokens and specified base colours. They are not proof that gradients, glass, focus, hover, text over effects or every responsive state passes. Rendered sampling is still required.

## 7. Standards-based release criteria

The next review must test the rendered page against the actual requirements, not just source tokens:

- **Reflow:** no loss of content or functionality and no two-dimensional scrolling for ordinary vertical content at 320 CSS px; test the 400% zoom equivalent. [W3C reflow guidance](https://www.w3.org/WAI/WCAG22/Understanding/reflow)
- **Target size:** WCAG 2.2 AA sets 24 × 24 CSS px as the minimum subject to defined exceptions. The implementation's 44px footer targets are a useful design margin, not a replacement for measuring all controls. [W3C target-size guidance](https://www.w3.org/WAI/WCAG22/Understanding/target-size-minimum)
- **Language:** the page's default language must be programmatically determinable; passages in another language need correct language metadata where required. A genuine Kiswahili edition must be translated and reviewed, not produced as unverified machine copy. [WCAG language guidance](https://www.w3.org/WAI/WCAG22/Understanding/language-of-page)
- **Search presentation:** page title, visible heading and main content should describe the same purpose; concise descriptive titles are preferable to vague or overlong ones. No ranking result is promised. [Google title-link guidance](https://developers.google.com/search/docs/appearance/title-link)
- **Privacy:** a static page without analytics still routes visitors to external communication services. The privacy wording must not imply those services do not process data. ODPC MSME guidance calls for understanding the data processed, purpose, storage, access and retention. [ODPC 2025 MSME guidance](https://www.odpc.go.ke/wp-content/uploads/2025/11/ODPC-%E2%80%93-Guidance-Note-on-Processing-by-MSMEs.pdf)

## 8. Main-branch reconciliation

At the start of this review, `main` was at `d798ece5fd74c18e751a5868ebd77ac8d14ab527`. PR #264 was 33 commits ahead and 0 behind, with a mergeable open PR. The main README still contained M-PESA Till **3511456** and merchant name **FELIX LWOVA**, while the proposed page had removed those details pending verification. That mismatch is a release-blocking documentation defect: repository guidance must not preserve payment instructions that the public page intentionally withholds.

The PR is the correct integration vehicle. Keep the work on its branch, update the documentation and regression checks there, wait for the new head's checks, then integrate through the PR. Do not bypass protected main with an unrelated direct commit.

## 9. Outstanding acceptance gates

Not yet demonstrated by source checks:
- Full Kiswahili translation and human review.
- Actual mobile and desktop browser screenshots.
- 320 CSS px reflow and 200% / 400% zoom.
- Keyboard-only completion of customer and discovery journeys.
- Screen-reader review of headings, link purpose, landmark order and focus movement.
- Rendered contrast checks across gradients, glass, hover, focus and contextual surfaces.
- Live verification of phone, WhatsApp and email links.
- Owner-approved work evidence and separate publication consent.
- Verified exact entrance and operating hours, if either is to be published.
- A fuller privacy notice if actual processing/retention warrants one.
- Usability sessions with a loc-care customer and at least one non-customer audience.

## 10. Final recommendation

Keep the proposed design and information architecture. Do not add more sections, another navigation dock, decorative complexity or unsupported claims. Improve it through accurate bilingual content, actual browser/device testing, validated service facts and observed visitor tasks.

**Status at this review:** proposed branch only; not yet merged or deployed. The live site remains whatever is published from `main`.
