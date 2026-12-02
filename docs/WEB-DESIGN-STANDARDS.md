# Don Feloh Website — Design and Publication Standards

**Status:** Current implementation standard · 24 November 2026

## Design thesis

Founder and author; distinct practices. NAKEBUSEN leads the commercial experience, with loc care as the primary customer journey. WARENA communicates technical capability. IKAI remains research / work in progress. GENJE is creative practice. FELOH Corpus is the shared knowledge and provenance record.

## Brand hierarchy

- Master lockup: **NAKEBUSEN · WARENA POWERED**; NAKEBUSEN is the primary name and WARENA is a restrained technical endorsement.
- Brand constitution: **GRACE · GRIT · GLORY**, expressed across the page: GRACE / NAKEBUSEN for the enterprise; GRIT / WARENA for infrastructure; GLORY / GENJE / GENJENESS for creative expression and greatness; FELOH remains the founder and author.
- Founder signature: **@donfelohke · #HisGenjeness**.
- Master positioning: **BEAUTIFUL ROOTS. SOVEREIGN SYSTEMS.**
- WARENA technical line: **FREEDOM IS A SYSTEM.**
- Supporting horizon language may use **SOVEREIGN FUTURES**, but must not replace the master positioning.
- Founder signature: **@donfelohke · #HisGenjeness**.

## Visual system

- Editorial Rooted Glass: forest-green hero and navigation, warm ivory reading surfaces, terracotta and ochre accents.
- Cormorant Garamond for expressive headings; Inter/system sans-serif for reading; JetBrains Mono/system monospace for technical labels.
- The hero uses a balanced two-column desktop composition and a single-column mobile layout. Its dark forest surface carries the identity through colour and typography. The H1 names loc care in Eldoret; the primary action opens WhatsApp; the secondary action leads to services and prices; the first-screen price panel preserves the exact starting/fixed distinction. The full ecosystem explanation stays in its own sections.
- The topbar names NAKEBUSEN first, with WARENA POWERED as a smaller endorsement and the loc-care locality as supporting information.
- GRACE, GRIT and GLORY are mapped in the relevant service, infrastructure and founder sections; a compact three-pillar explanation appears after the founder biography. The full ceremonial lockup is reserved for the footer.
- Restrained glass is used for the hero terminal identity strip, hero price panel, topbar and floating dock. Solid opaque fallbacks are mandatory.
- The voluntary-support destination may use a near-opaque glass-terminal panel with a clear terminal label and a direct enquiry action. It remains visually and semantically separate from service payment information; no unverified support payment reference is displayed.
- Service cards, prices, booking information, contact details and payment instructions remain opaque and readable.
- Text-first publication. No rendered images, SVG artwork, ornamental image assets, stock imagery, unapproved customer photography, remote fonts, analytics, trackers, JavaScript runtime, CMS or external runtime dependencies.

## Experience hierarchy

1. Hero: NAKEBUSEN proposition, Eldoret loc-care offer, published price preview and direct enquiry action.
2. In-page index: clear routes to Loc Care & Prices, Digital / WARENA, Visit & Contact, and Founder & Work.
3. NAKEBUSEN LOCS: approved services and prices, service decision guide, four-stage appointment agreement, customer FAQ, image-consent and health boundaries.
4. DIGITAL / WARENA: practical technical engagements, individual feasibility, discovery-to-handover method and data/access safeguards.
5. Visit & Contact: location, directions, home-call conditions and contact methods directly after the commercial service paths.
6. Founder & Work: founder biography and brand architecture, followed by distinct IKAI research, GENJE creative practice and FELOH Corpus governance/provenance.
7. Footer: manual service-payment safeguards and voluntary support kept separate.

The fixed mobile dock remains three items: Locs, Digital and Visit. The in-page index carries secondary navigation without adding a second fixed navigation system.

## Business and editorial invariants

- ONLY NAKEBUSEN TRANSACTS.
- Retouch & Styling — KES 700 (fixed for the listed scope); Sisterlocs Retie — KES 1,500 (fixed for the listed scope); Artificial Locs Installation — fixed at KES 3,500.
- An enquiry does not confirm a booking. Availability and final terms are agreed directly.
- No braiding or shaving claims. Do not invent availability, hours, credentials, testimonials, service inclusions, durations, preparation requirements or guarantees.
- Distinguish Retouch & Styling (existing loc maintenance/styling), Sisterlocs Retie (retightening an established installation) and Artificial Locs Installation (new artificial loc installation); do not imply unapproved inclusions.
- WARENA candidate capabilities must remain qualified by individual feasibility, availability, scope, price and support confirmation. Never request passwords, private keys, PINs or one-time codes in an enquiry; client-data access requires permission.
- IKAI must remain labelled RESEARCH / WORK IN PROGRESS; GENJE remains creative practice/research; FELOH Corpus remains governance and provenance. A repository or research note is not proof of a deployed product or validated implementation.
- Where a current, specific research record materially supports a public explanation, link the dated artefact directly and state its maturity beside the link. Proposed protocols must not be presented as completed tests, benchmarks or deployments. Keep the homepage selective; specialist repositories remain the full record.
- Service payments and voluntary support are distinct. Preserve approved payment facts and manual verification safeguards; public payment copy must explain customer actions, not internal implementation.
- Current location wording: Beside King's Square · Kisumu Road · Eldoret Town · Uasin Gishu · Kenya. The owner-supplied Google Maps link is orientation only; exact destination and entrance remain unverified. Former F743+R35 / QE9 references are superseded.
- English is the default; Kiswahili is available through native controls. Mark language changes with correct lang attributes.
- NAKEBUSEN's business history must remain distinct from the founder's personal biography.

## Accessibility and responsive behaviour

- One descriptive H1, logical heading hierarchy, semantic landmarks and skip navigation.
- Keyboard access and visible focus; primary controls at least 44 × 44 CSS pixels. The clipped native language radio controls must retain a visible focus indicator on their visible EN/SW labels.
- Reflow at 320 CSS pixels without horizontal scrolling; fixed navigation must not obscure focused content or anchor destinations.
- Respect system colour scheme, reduced motion and reduced transparency.
- Test both languages, light/dark modes, zoom/reflow, keyboard flow, contrast, screen-reader landmarks and actual glass surfaces. Automated source tests are not a WCAG conformance claim.

## Architecture and publication

- One static HTML page and one authored CSS stylesheet; no client-side script.
- GitHub Pages workflow stages an explicit public allowlist: index.html, assets/css/site.css, and optional robots.txt, sitemap.xml, CNAME, .nojekyll.
- Tests, internal documentation, repository metadata and unapproved assets are not included in the Pages artifact.
- A passing source test does not establish browser behaviour or deployment. Record the deployed commit and inspect the live URL separately.

## Customer-content depth

- Provide a decision guide for each approved loc-care service without inventing inclusions, products, durations or preparation requirements.
- Explain what information helps an enquiry, what must be agreed before work and how home-call coverage/travel is confirmed.
- Use native HTML FAQ disclosure elements; preserve keyboard access and the static/no-script architecture.
- State that enquiry photos are not publication consent; identifiable client images require separate explicit permission.
- Keep health language within a loctician's professional boundary: no diagnosis or treatment claims; direct persistent or concerning symptoms to qualified health professionals.
- Digital engagements must describe discovery, scope, authorisation, testing and handover while keeping candidate capabilities individually assessed.
- IKAI must remain RESEARCH / WORK IN PROGRESS; GENJE remains creative practice; the FELOH Corpus remains governance/provenance. Do not convert research into product or deployment claims.
- Public payment copy must explain when to pay, what to verify and what not to share. Do not expose internal API/STK/automation implementation notes.


## 2026-11-30 — Rooted Glass / Editorial Terminal refinement

- The first screen uses a clear NAKEBUSEN loc-care proposition, one WhatsApp enquiry CTA and a service/pricing panel.
- Terminal labels are decorative wayfinding, not instructions users must understand.
- Glass surfaces remain restrained and high-contrast; body copy and service details must remain readable without blur effects.
- Forest/near-black is the structural palette; gold is reserved for hierarchy and price emphasis; emerald is used for terminal and voluntary-support cues.
- The service catalogue distinguishes two published price(s) from the fixed Artificial Locs Installation price.
- Voluntary support is linked from the page index and has a separate destination, copy block and CTA. It is never merged with service checkout or M-PESA instructions.
- Preserve static HTML/CSS, bilingual content, keyboard focus, reduced-transparency fallback, reduced-motion behavior, and minimum touch target sizing.


## 2026-11-30 — NAKEBUSEN 2.1 customer decision support

- Add a bilingual native FAQ for price distinctions, appointment confirmation, home visits and client-image publication consent.
- Keep WhatsApp as the primary conversion route and expose the telephone option as a secondary route.
- Add a locally hosted SVG favicon; do not add stock or synthetic portfolio imagery.
- Genuine portfolio photography requires separate, explicit permission from identifiable clients.
- Native `details/summary` disclosures must remain keyboard accessible and work without JavaScript.
- Keep the support destination and manual service-payment instructions separate.
