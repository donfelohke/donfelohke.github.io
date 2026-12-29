# Final FELOH Public Website Proposal

**Date:** 29 December 2026  
**Status:** Owner-facing final proposal for the seven-page public experience. This is a design and content proposal, not a claim that every proposed change is implemented or deployed.  
**Canonical source:** The eight-repository identity map and metadata standard in [FELOH Corpus](https://github.com/donfelohke/Black-Afrika).  
**Implementation constraint:** Static HTML and CSS, minimal local JavaScript only where necessary; text-first, image-free, mobile-first, no framework, CDN, remote font, tracking or analytics.

## 1. Experience objective

Build one public front door that makes the ecosystem understandable without flattening its distinct practices, and makes the NAKEBUSEN customer route immediately usable.

The site has two ordered journeys:

1. **Customer journey:** discover NAKEBUSEN → understand the three services and prices → enquire by call or WhatsApp → agree scope, availability and timing directly → receive human confirmation → verify payment details before paying.
2. **Portfolio journey:** understand F3L0H → explore GRACE / GRIT / GLORY → inspect selected work → follow research and evidence → reach the specialist repositories.

The customer path must be immediately visible. The wider portfolio must be discoverable without becoming a barrier to a service enquiry.

## 2. Canonical identity model

- **F3L0H / FELOH:** founder, author, human decision-maker and connecting public identity; not a fourth practice.
- **GRACE · NAKEBUSEN — The Black Pearl:** loc-care enterprise and the only commercial transaction interface.
- **GRIT · WARENA:** systems engineering, infrastructure and libre-first computing.
- **GLORY · GENJE:** Genge-rooted creative expression across CODE · SOUND · MOVEMENT · EXPERIENCE.
- **IKAI:** reflective-computing research and integration studies; work in progress, not a released product.
- **Black-Afrika:** Afrika research, recovery, preservation and documentation — Research & Knowledge Preservation.
- **FELOH Corpus:** shared identity, terminology, evidence, governance and cross-project knowledge navigation; canonical governance documentation is housed in Black-Afrika.
- **Gallery:** rights, consent, attribution, provenance and channel-specific publication governance; not a practice domain or public asset CDN.
- **Public website:** presentation and discovery layer. Specialist repositories remain authoritative for their own facts and maturity.

**ONLY NAKEBUSEN TRANSACTS.** WARENA enables; IKAI investigates; GENJE creates; the Corpus governs shared knowledge; Gallery preserves asset provenance.

## 3. Seven-page information architecture

### 01 — Home · `index.html`

**Primary job:** Convert relevant local visitors into informed NAKEBUSEN enquiries while introducing the wider ecosystem.

**Hero copy direction**

> **NAKEBUSEN — THE BLACK PEARL**  
> **Beautiful Roots.**  
> Considered loc care in Eldoret, Kenya.  
> **NAKEBUSEN · LOCS · ELDORET, KENYA**

Primary action: **Call / WhatsApp to enquire**.  
Secondary action: **Explore the work**.

Immediately below the hero:
- Three approved service names and prices.
- A concise note that enquiries are not confirmed bookings.
- Eldoret location orientation and visit route.
- A compact GRACE · GRIT · GLORY ecosystem preview.
- A source-linked route into Work and Research.

Do not lead with a long founder biography, generic mission statement or abstract slogan. The first viewport should answer: what is offered, where, and how to enquire.

### 02 — About · `about.html`

**Primary job:** Explain the author and the relationship between the practices.

**Lead:** One author. Distinct practices. Shared direction.

Explain F3L0H as founder/author and the GRACE / GRIT / GLORY triad:
- GRACE = NAKEBUSEN.
- GRIT = WARENA.
- GLORY = GENJE / GENJENESS.

Then explain IKAI, Black-Afrika / FELOH Corpus and Gallery as supporting research/governance functions, not extra commercial practices. Link each identity to its canonical repository.

### 03 — NAKEBUSEN · Services · `nakebusen.html`

**Primary job:** Provide a reliable service decision and enquiry page.

Use only the approved current public menu:

| Service | Price | Scope |
|---|---:|---|
| Retouch & Styling | KES 700 | Confirm individual requirements directly |
| Sisterlocs Retie | KES 1,500 | Confirm individual requirements directly |
| Artificial Locs Installation | KES 3,500 | Mid-back length; required materials included |

Additional work or costs require prior discussion and customer approval. Do not advertise braiding, shaving, facials, general hair care or unapproved nail services as public menu items.

Include:
- Enquiry is not a booking.
- Availability, suitability, timing and final scope are confirmed directly.
- Payment recipient and amount must be verified before authorisation.
- Never share an M-PESA PIN or one-time code.
- Link to the specialist NAKEBUSEN repository and its service/payment policies.

**ONLY NAKEBUSEN TRANSACTS.** No WARENA, GENJE, IKAI, research or Gallery checkout.

### 04 — Practices · `practices.html`

**Primary job:** Distinguish the three practices and prevent role confusion.

Use three clear editorial sections:
- **GRACE · NAKEBUSEN — ROOT:** loc care, craft, heritage and enterprise.
- **GRIT · WARENA — CAPABILITY:** GNU/Linux, systems engineering, reproducibility, infrastructure and user control.
- **GLORY · GENJE — EXPRESSION:** Genge-rooted digital arts, sound, movement, livecoding and performance.

Follow with supporting roles:
- **IKAI — INTEGRATION / RESEARCH**
- **Black-Afrika — RESEARCH & KNOWLEDGE PRESERVATION**
- **FELOH Corpus — SHARED GOVERNANCE & KNOWLEDGE COORDINATION**
- **Gallery — ASSET GOVERNANCE**

Every section must link to its specialist repository. Avoid describing all practices as services offered for hire.

### 05 — Work · `work.html`

**Primary job:** Show inspectable work, not an inflated project catalogue.

Organise by domain and label maturity:
- Implemented and tested.
- Research in progress.
- Proposed architecture.
- Creative work / rehearsal / performance / release.
- Archived or historical records.

Every item should contain a concise problem, actual mechanism, evidence link, status and limitation. Do not label a research dossier as a product, or a passing synthetic test as proof of production readiness.

### 06 — Research · `research.html`

**Primary job:** Provide an accessible entry to the research programme and its evidence.

Lead with:

**BEFORE AFRICA · AFRICA TODAY · BECOMING AFRICA**

The page should introduce the scope of Black-Afrika research: peoples, homelands, histories, civilisations, cultures, philosophies, knowledge systems and contributions to humanity, from human origins toward humanity's multiplanetary and cosmic future.

Provide navigable research domains, source-linked dossiers, methods and explicit gaps. Preserve distinctions between primary evidence, attributed testimony, interpretation, hypothesis, proposal and unknown. The page is an index into an ongoing programme, not a claim that all research is complete.

### 07 — Visit · `visit.html`

**Primary job:** Help a prospective NAKEBUSEN customer make contact and understand the Eldoret visit route.

Use:
- **NAKEBUSEN · LOCS · ELDORET, KENYA**
- Eldoret Town, Uasin Gishu County.
- Owner-supplied map pin as an orientation reference only; do not claim the exact shop entrance is verified.
- Call and WhatsApp contact.
- Walk-in / direct enquiry language only where supported by current operating practice.
- Home visits only by direct discussion; do not imply automatic availability.

Show the sequence: enquire → discuss service and scope → agree availability and timing → receive direct confirmation → verify payment details where applicable.

## 4. Global shell and navigation

### Header

- **Left:** GRACE · GRIT · GLORY; NAKEBUSEN; The Black Pearl.
- **Middle group:** Call action, EN/SW language control, Powered by WARENA. These are visually balanced as a group, not forced into a mathematically centred single item.
- **Right:** F3L0H; @donfelohke; #HisGenjeness.

Keep the header compact and legible. Do not let identity ornament displace the customer action.

### Floating dock

Five independent floating actions:
1. Home
2. Services
3. Visit
4. Work
5. WhatsApp

The first four retain visible text labels. WhatsApp may use an icon-only treatment only when its accessible name and focus label are present. The dock must not obscure content, keyboard focus, mobile safe areas or form controls.

### Navigation rules

- The NAKEBUSEN service route is always one action away.
- Work and Research are discovery routes, not commercial funnels.
- Specialist repository links are explicit and labelled by identity.
- Do not use a generic “Services” label for WARENA, GENJE or IKAI.
- Do not route independent-work enquiries to NAKEBUSEN payment instructions.

## 5. Visual and interaction direction

**Design language:** editorial precision × restrained glass-terminal detail × organic warmth.

- Near-black / AMOLED foundation with warm, high-contrast text.
- Clear typographic scale and short, intentional copy blocks.
- Restrained accent colours with semantic purpose.
- Squircle or soft-corner floating controls where they improve affordance.
- Selective translucent surfaces only where they improve grouping or hierarchy; no glass-everywhere treatment.
- Borders are optional, not the default separator.
- Responsive layout must prioritise narrow screens and thumb reach.
- Motion is subtle, optional and reduced-motion aware.

**Current hard constraints:** no images, photographs, SVG illustrations, fabricated gallery, QR code, remote fonts, CDN, analytics, tracking, autoplay, scroll hijack, heavy 3D or frontend framework. Do not add visual media as a shortcut for “eyecandy”; use hierarchy, rhythm, typography, copy and purposeful interaction.

## 6. Language and accessibility

The EN/SW toggle is currently implemented on the homepage only. The final experience should support complete English and Swahili across all seven pages, including:
- Page copy and metadata.
- Navigation labels and accessible names.
- Buttons, forms, validation and confirmation states.
- Service and payment safeguards.
- Footer and legal/privacy links.

Until the full translation and review is complete, clearly describe the site as **homepage language toggle implemented; subpage translation pending**. Do not imply the whole website is bilingual.

Accessibility acceptance:
- Semantic landmarks and heading order.
- Keyboard-operable navigation and controls.
- Visible focus states.
- Contrast checked against actual rendered colours.
- Reflow without horizontal overflow at narrow widths and zoom.
- Touch targets and safe-area spacing.
- Reduced-motion support.
- Accessible labels and error messages.
- No information conveyed by colour alone.

Do not claim WCAG conformance until the implemented pages have been tested against a stated version and criteria.

## 7. Technical implementation

- Seven independently addressable HTML documents.
- Shared local CSS tokens and components; avoid duplicated, drifting page shells.
- Minimal local JavaScript for the language control and only necessary interactions.
- No runtime dependency on external services for core content or navigation.
- Use relative internal links and canonical metadata for each page.
- Keep structured data limited to verifiable facts; do not invent business hours, ratings, testimonials or credentials.
- Ensure all links, telephone/WhatsApp routes and repository destinations are tested.
- Preserve direct access to pages when JavaScript is unavailable.

## 8. Content ownership and update rules

| Content | Source of truth |
|---|---|
| NAKEBUSEN services, prices, location and payment safeguards | NAKEBUSEN repository |
| WARENA engineering claims and maturity | WARENA repository |
| GENJE creative work, authorship and provenance | GENJE repository, with Gallery approval for assets |
| IKAI research status and participant safeguards | IKAI repository |
| Afrika research, recovery, preservation and documentation | Black-Afrika |
| Shared identity, terminology, evidence and research governance | FELOH Corpus (governance framework housed in Black-Afrika) |
| Asset rights, consent and publication clearance | Gallery |
| Public presentation and navigation | This website repository |
| Founder profile and authored portfolio orientation | `donfelohke` repository |

When a specialist fact changes, update its source repository first, then update public copies and record the reconciliation. Do not let the website silently become a competing authority.

## 9. Release gates

The final website is ready only when all are true:

1. Seven routes are present, linked and directly addressable.
2. Every page uses the canonical repository identities and correct role boundaries.
3. NAKEBUSEN services, prices, location and safeguards match the specialist source.
4. Every public claim links to evidence or is clearly framed as authored positioning.
5. All internal, external, telephone and WhatsApp links are checked.
6. EN/SW coverage is complete and reviewed on all seven routes, or the incomplete state is explicitly disclosed.
7. Keyboard, focus, contrast, reflow, reduced-motion and touch-target checks are recorded.
8. No prohibited remote dependencies, tracking or unapproved media are present.
9. Static checks and GitHub Pages deployment succeed.
10. The deployed public site is fetched and checked after the successful deployment; source commit alone is not proof of live publication.

## 10. Recommended final homepage hierarchy

1. Compact global header.
2. NAKEBUSEN hero with one clear primary enquiry action.
3. Three-service price strip with scope clarity.
4. Eldoret visit/contact block and booking/payment safeguards.
5. GRACE · GRIT · GLORY practice overview.
6. Selected work with maturity labels.
7. Research programme preview.
8. Footer with repository directory, F3L0H identity and LOCS · LINUX · LIVE.

This sequence protects conversion while making the wider body of work discoverable. The page should feel like one authored system, not eight unrelated repositories squeezed into a brochure.

---

**Decision summary:** Keep the seven-page architecture; make NAKEBUSEN the immediate customer path; make the FELOH ecosystem the secondary discovery path; use the new repository identities consistently; keep specialist repositories authoritative; preserve the image-free, static and local-first constraints; and treat translation, accessibility and deployment verification as explicit release gates.

## Canonical dictionary

The [FELOH Canonical Dictionary & Metadata Vocabulary](https://github.com/donfelohke/Black-Afrika/blob/main/docs/FELOH-CANONICAL-DICTIONARY-AND-METADATA-VOCABULARY-2026-12-29.md) is the controlling cross-repository source for exact identities, metadata text, shared definitions, evidence/maturity labels and naming rules. Specialist sources remain authoritative for their own facts and release status.
