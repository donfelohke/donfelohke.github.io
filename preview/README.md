# FELOH flagship website preview

This directory contains a standalone redesign proposal. It is intentionally isolated from the existing root website so the current GitHub Pages site remains unchanged.

## Preview entry point

- `index.html` — homepage
- `ecosystem.html` — institutional overview
- `black-afrika.html` — FELOH Corpus / knowledge preservation
- `warena.html` — engineering and technology
- `genje.html` — creative expression
- `ikai.html` — research and experimentation
- `nakebusen.html` — commercial loc-care practice
- `about.html`, `work.html`, `research.html`, `contact.html`
- `practices.html`, `visit.html` — preserved legacy route paths; `practices.html` presents the five institutions, not a competing taxonomy
- `assets/site.css`, `assets/site.js` — shared presentation and navigation

## Authorship and communication standards

The preview applies the shared FELOH communication standards:

- [First-Person Voice & Authorship](https://github.com/donfelohke/Black-Afrika/blob/main/standards/communication/FELOH-FIRST-PERSON-VOICE-AND-AUTHORSHIP-STANDARD.md) — F3L0H is the human author; FELOH is the connected body of work and canon.
- [Copy Research & Validation](https://github.com/donfelohke/Black-Afrika/blob/main/research/FELOH-COPY-RESEARCH-AND-VALIDATION-PROTOCOL.md) — source-backed claims, research records and publication gates.
- [Narrative & Messaging Architecture](https://github.com/donfelohke/Black-Afrika/blob/main/standards/communication/FELOH-NARRATIVE-AND-MESSAGING-ARCHITECTURE.md) — audience routes and distinct practice narratives.
- [Editorial Style & Expression](https://github.com/donfelohke/Black-Afrika/blob/main/standards/communication/FELOH-EDITORIAL-STYLE-AND-EXPRESSION-GUIDE.md) — language, terminology, accessibility and bilingual review.
- [Copy Patterns & Exemplars](https://github.com/donfelohke/Black-Afrika/blob/main/standards/communication/FELOH-COPY-PATTERNS-AND-EXEMPLARS.md) — reusable page and message patterns.

The About route explicitly distinguishes the author (F3L0H) from the authored body of work (FELOH). Kiswahili candidate wording remains DRAFT and must be reviewed by a fluent Kenyan Kiswahili editor.

## Boundaries

- The root website and its existing URLs are not changed by this preview.
- The five canonical institutions are Black-Afrika, WARENA-Digital, GENJE-Digital-Natives, IKAI-Reflective-Computing and NAKEBUSEN-The-Black-Pearl.
- Grace / Grit / Glory is an expression triad (NAKEBUSEN / WARENA / GENJE), not an alternate institution list.
- Gallery is a shared rights-and-provenance support layer, not a sixth institution.
- Only NAKEBUSEN is a commercial transaction destination.
- Repository links use the canonical repository names.
- The design uses CSS and typography rather than images or external assets.
- Project descriptions are intentionally conservative; current status should be verified against source repositories before launch.

## Release gates before replacement

1. Maintain the translation system first: consult `docs/TRANSLATION-AND-TERMINOLOGY-GOVERNANCE.md`, `translations/glossary.en-sw.csv` and `translations/route-register.csv`. Translate the 13 routes only after terminology reconciliation; obtain fluent human editorial review and owner sign-off for brand and high-risk customer copy. A persistent EN/Kiswahili draft-preview toggle is available on all 13 routes. It applies mapped draft entries only, identifies Kiswahili as draft and does not represent production approval or full parity.
2. Verify all contact, map, WhatsApp and payment details with the owner.
3. Validate all repository and page links. Static checks now cover all 13 preview HTML routes and local link targets. Five direct GitHub file links were fetched successfully, and canonical repository README records were confirmed for the six linked repositories.
4. Run HTML/CSS checks and the Chromium desktop/mobile browser-acceptance workflow. This is not a substitute for Safari/Firefox or real-device testing.
5. Complete manual keyboard and screen-reader testing, contrast review, reduced-motion and forced-colour checks. Automated contracts cover landmarks, focus styling, Escape handling, palette contrast and reduced-motion/forced-colour CSS. The Chromium workflow runs axe-core WCAG 2.0/2.1/2.2 A/AA and best-practice scans across all preview routes and uploads desktop/mobile screenshots. Automated scans do not establish full WCAG conformance; manual review is required.
6. Review copy, SEO metadata, sitemap, canonical URLs and structured data. Preview includes WebSite and NAKEBUSEN-only HairSalon schema plus a candidate root sitemap and migration map.
7. Obtain owner approval before moving the preview into the root website or changing GitHub Pages output.

## Refinements in this review pass

- Reworked the homepage around a clearer first-person proposition, source-backed selected work, the five institutional mandates and a distinct NAKEBUSEN commercial pathway.
- Rebuilt Work as a status-aware portfolio, including African knowledge programmes, the civilian aerospace programme, the WARENA MAVERIK auditor, IKAI research and GENJE creative-practice boundaries.
- Rebuilt Research as a programme atlas with temporal framing, research questions, current status and evidence discipline.
- Deepened the Black-Afrika, WARENA, GENJE and IKAI pages using their canonical repository mandates and documented boundaries.
- Clarified professional collaboration routes separately from NAKEBUSEN customer enquiries.
- Added page-specific canonical, Open Graph and description metadata across the preview.
- Added homepage social metadata and a canonical preview URL.
- Preserved explicit project-status caveats rather than implying prototypes or deployments exist.
- Expanded NAKEBUSEN payment guidance with the Till and merchant verification safeguards already published on the current live site.
- Replaced the mobile hamburger with an always-visible, horizontally scrollable native navigation row; primary routes remain keyboard reachable without JavaScript.
- Added a persistent EN/Kiswahili draft-preview toggle across all 13 routes. It applies mapped draft inventory entries before injecting controls, preserves the selected language across routes and clearly identifies unapproved Kiswahili.

These changes improve structure and content, but do not close browser, accessibility, bilingual, external-link, sitemap or owner-verification release gates. The preview canonical URLs intentionally point to the isolated `/preview/` path; they must be revised during any approved root-site migration.


## Release-gate work added

- Preserved `practices.html` and `visit.html` in the preview so existing public routes have real content rather than becoming 404s.
- Reconciled NAKEBUSEN contact and business details against the current root-site source: phone/WhatsApp, email, owner-supplied map pin, Malel / Eldoret–Kapsabet / Kisumu Road (C39) locality wording, three prices, M-PESA Till payment details (merchant FELIX LWOVA; Till 3511456). Customer-facing copy must not use “Buy Goods”.
- Kept the exact shop entrance, opening hours and immediate availability explicitly unverified.
- Added WebSite structured data to the FELOH homepage and HairSalon structured data only to NAKEBUSEN, without invented street address, opening hours, ratings or coordinates.
- Added a candidate root sitemap and a route-by-route migration map. Neither is published to production.
- Added dependency-free accessibility and contrast contracts and a Chromium desktop/mobile browser-acceptance workflow.
- Added a Kiswahili editorial brief. A preview-only EN/Kiswahili draft switch is now available on all 13 routes; it loads the route dictionary and applies only explicitly mapped draft entries. Unmapped source text may remain English, and the interface labels the Kiswahili state as unapproved. This is a review aid, not complete bilingual parity or production approval. No production `hreflang` is exposed.


## Translation system established — 30 December 2026

A maintained English–Kiswahili translation foundation now exists:

- `docs/TRANSLATION-AND-TERMINOLOGY-GOVERNANCE.md` defines terminology rules, editorial voice, status values, translation workflow, review responsibilities and release gates.
- `translations/glossary.en-sw.csv` is the controlled termbase with English terms, candidate Kiswahili equivalents, definitions, usage rules and explicit review statuses.
- `translations/route-register.csv` tracks all 13 preview routes and their translation/review status.
- `translations/README.md` and `translations/sw/README.md` define maintenance and publication rules.

Candidate Kiswahili equivalents are not represented as approved translations. All 13 preview routes have structured Kiswahili drafts pinned to their exact English source revisions. Every route remains `DRAFT`, not approved. The preview-only EN/SW switch loads these drafts and applies only source units explicitly mapped to dictionary keys; unmapped source units remain in English. The interface labels Kiswahili as a draft and warns that some source text may remain English. This controlled preview does not establish complete parity, human editorial approval or production readiness. All routes require fluent Kenyan Kiswahili editorial review; NAKEBUSEN and Visit additionally require owner review of service, location, appointment and payment safeguards. Production `hreflang` remains disabled until parity, editorial review and owner sign-off pass.


## Header and navigation refinement — 30 December 2026

- Replaced the generic F3L0H header lockup with the approved three-zone identity: Grace · Grit · Glory / NAKEBUSEN — The Black Pearl; Call, English/Kiswahili review status and Powered by WARENA; F3L0H, @donfelohke and #HisGenjeness.
- Added a direct NAKEBUSEN call action and a dedicated NAKEBUSEN route in the primary navigation.
- Replaced the mobile hamburger with an always-visible, horizontally scrollable native navigation row. All primary destinations remain visible to keyboard and assistive-technology users without JavaScript.
- The language indicator states EN active and SW in review. It is deliberately informational, not a language switch; the Kiswahili dictionaries remain drafts pending parity and human editorial sign-off.
- Updated desktop/mobile browser tests and static contracts for the new header, navigation and language-review state.

This is a reviewable design refinement only. Production root files and publishing configuration remain untouched.


## Validation after header and translation-register reconciliation

The latest PR head passes all four GitHub Actions workflows:
- Static site validation.
- Site checks.
- GitHub Pages build/validation (the PR workflow does not deploy production).
- Chromium desktop/mobile browser acceptance across all 13 routes.

The new translation regression contract verifies that all 13 Kiswahili JSON drafts parse, remain marked `DRAFT`, carry the exact current Git blob SHA of their English source route, include the shared header/navigation keys and no longer contain the removed mobile-menu label. Browser acceptance confirms the native navigation remains visible, horizontally scrollable and keyboard reachable at the mobile viewport. This does not replace human Kiswahili editorial review or manual screen-reader testing.


## Editorial, conversion and release-test work — 30 December 2026

- Homepage now offers two explicit routes: FELOH work and NAKEBUSEN services/prices. A concise Eldoret price pathway exposes all three published prices before the proof and five-institution portfolio sections.
- NAKEBUSEN Services now explains the enquiry-to-confirmation sequence and adds preferred-day/time prompts to service-specific WhatsApp enquiries. Prices, scope and payment safeguards remain explicit.
- Visit now links to Services & prices and marks NAKEBUSEN as the active parent navigation item.
- Work meta description is within the 155-character editorial target.
- The full 13-route editorial and conversion review is recorded in `../docs/FLAGSHIP-EDITORIAL-AND-CONVERSION-AUDIT-2026-12-30.md`.
- Manual TalkBack, NVDA and real-device procedures are recorded in `../docs/MANUAL-ACCESSIBILITY-AND-DEVICE-TEST-PLAN.md`. Manual execution is not yet evidenced.
- The Kiswahili reviewer brief and per-route sign-off matrix are in `../translations/KISWAHILI-HUMAN-REVIEW-PACK.md`. No human editor sign-off has been recorded.


## Benchmark-led design pass — 30 December 2026

The design is informed by three different reference classes rather than copied from one brand:

- **Global beauty groups (L’Oréal):** borrow disciplined brand architecture, clear division-level navigation and consistent presentation. Do not imitate campaign-heavy imagery or enterprise scale.
- **Specialist service businesses:** make service scope, published prices, location, enquiry and appointment confirmation easy to understand before contact.
- **Independent professional portfolios:** make selected work inspectable through source records, contribution, status, limitations and outcomes. Do not substitute repository links or ambition statements for case studies.

The second visual pass strengthens the editorial reading hierarchy on the existing routes:
- Work records now have a clearer evidence/status treatment and a restrained left-edge editorial marker.
- Institutional rows use a stronger typographic hierarchy between institution name, mandate and repository path.
- NAKEBUSEN service prices and appointment steps receive clearer visual separation without introducing invented claims or extra transaction paths.
- Long-form page headings, paragraphs and callouts receive consistent measure and reading rhythm.
- Responsive layouts, the no-image/no-remote-asset policy and the existing bilingual draft warning are retained.

This is a presentation refinement, not a claim that the remaining portfolio evidence, translation review or manual acceptance gates are complete.



## Homepage composition pass — 30 December 2026

- Rebalanced the desktop hero into a clear editorial sequence: proposition on the left; explanation and the two principal pathways on the right; orientation markers below.
- Preserved the mobile-first stacked reading order and kept the NAKEBUSEN services/prices pathway directly after the hero.
- Improved service-price card hover/focus feedback and made institutional-row navigation feedback more legible without adding motion for reduced-motion users.
- Kept the homepage text, translation source units, route dictionaries, business facts and production root unchanged. This tranche is CSS-only.

The purpose is to make the first screen easier to scan while keeping commercial conversion and the FELOH portfolio equally discoverable. Browser acceptance is required before treating the refinement as validated.
