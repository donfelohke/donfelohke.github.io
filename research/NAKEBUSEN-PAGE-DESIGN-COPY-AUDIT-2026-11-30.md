> **Current correction — 27 December 2026:** This dated document is retained for provenance, not current publication authority. NAKEBUSEN does not offer braiding. Independent-work correspondence is non-financial; the former Support Us payment route is withdrawn. **ONLY NAKEBUSEN TRANSACTS commercially.**

# NAKEBUSEN Page Design & Copy Audit Addendum — 30 November 2026

**Status:** Source audit and approved corrective implementation  
**Repository:** `donfelohke/donfelohke.github.io`  
**Baseline:** `main` after PR #239, merge commit `1e796c6c7a597a0c8052da9f36420779909ca5c3`  
**Scope:** Public homepage hero, first-screen hierarchy, price-panel treatment, copy alignment and publication safeguards  
**Method:** Direct review of `index.html`, `assets/css/site.css`, `tests/test_site.py`, `docs/WEBCOPY.md`, `docs/PUBLIC-FACTS-REGISTER.md`, `docs/SERVICE-CATALOG.md`, `docs/WEB-DESIGN-STANDARDS.md` and the prior design/copy research. External standards cross-check against WCAG 2.2 and Google Search Central.  
**Evidence boundary:** This is a repository/source audit, not a screenshot-based browser audit, customer study, human Kiswahili review, screen-reader test, performance test or WCAG conformance assessment.

## 1. Executive finding

PR #239 improved the loc-care descriptions, service-card readability and editorial spacing. One important hierarchy regression remained: the homepage H1 was changed to **“Beautiful roots. Your way.”**, while the current approved website copy specifies **“Loc care in Eldoret.”** The poetic line is useful brand language, but it does not identify the service and locality as directly as the approved H1.

The hero also retained a translucent price-panel fill even though the design standard reserves glass treatment for navigation and selected identity surfaces, while prices and service information should sit on opaque, predictable backgrounds.

The corrective pass restores the approved service-first H1, makes the WhatsApp action explicit, retains the supporting brand proposition, and makes the price panel opaque. It does not introduce a new design system or imagery.

## 2. Findings and disposition

| Priority | Finding | Evidence | Corrective disposition |
|---|---|---|---|
| P0 | H1 and approved copy diverged | `docs/WEBCOPY.md` specifies “Loc care in Eldoret.”; post-PR #239 HTML used “Beautiful roots. Your way.” | Restore “Loc care in Eldoret.” as the single H1. Retain “Beautiful roots. Your way.” as supporting brand language elsewhere, not the primary task label. |
| P1 | Hero proposition was less service-specific than the approved source | The approved copy names loc care, reties and styling; the current hero proposition only said care “with your preferences at the centre.” | Restore the approved proposition: “Thoughtful loc care, reties and styling — shaped around your hair, your preferences and your way.” |
| P1 | Primary CTA wording was less direct | “Start a WhatsApp enquiry” is understandable, but the canonical CTA is “Enquire on WhatsApp.” | Align CTA wording with the approved copy; keep the existing direct NAKEBUSEN WhatsApp destination. |
| P1 | Price panel used a translucent fill | `site.css` used a translucent gradient on the hero price panel; the design standard requires opaque, legible service and price surfaces. | Use a solid forest surface. Keep glass treatment for navigation surfaces only. |
| P2 | Hero supporting copy needed a more useful decision sequence | Previous copy repeated “routine maintenance” and “artificial loc installation” without clearly telling visitors what to do next. | Explain the three-service comparison, published price and direct scope discussion in one concise paragraph. |
| P2 | Regression tests followed the changed copy rather than the canonical source | The PR #239 test update removed the approved H1 assertion. | Assert the approved H1, proposition, eyebrow and primary CTA so later copy edits cannot silently displace the task-first hierarchy. |

## 3. Corrected first-screen copy

**Eyebrow:** NAKEBUSEN · LOCS · ELDORET, KENYA

**H1:** Loc care in Eldoret.

**Proposition:** Thoughtful loc care, reties and styling — shaped around your hair, your preferences and your way.

**Supporting copy:** Choose from three loc-care services in Eldoret. Compare the scope and published price, then discuss your preferred finish and exact requirements directly with NAKEBUSEN.

**Primary CTA:** Enquire on WhatsApp

**Secondary CTA:** Compare services & prices

**Location:** Beside King's Square · Kisumu Road · Eldoret Town, Kenya.

Kiswahili remains a separately authored language state. The revised Kiswahili strings are a founder-directed draft and must not be described as independently reviewed or verified.

## 4. Visual direction to retain

- Keep the existing Rooted Editorial Service Portal: forest/near-black structure, warm ivory text, terracotta and ochre accents, editorial serif headlines, readable sans-serif body text and restrained monospace labels.
- Preserve the desktop two-column hero and mobile single-column order: service proposition, primary enquiry, location and price summary.
- Keep the price summary visible early, with the exact same three approved service names and prices as the service cards.
- Use an opaque price surface. Do not place prices, service descriptions, payment details or long-form copy on translucent glass.
- Keep the topbar and floating dock as the only principal glass-navigation treatments.
- Keep the page text-first. Do not add generated campaign art, stock photography or client images to the website. Client imagery requires separate, explicit publication consent and provenance.
- Retain native HTML/CSS, the bilingual EN/SW states, local assets and the no-runtime/no-tracking/no-remote-font policy.

## 5. Commercial and identity invariants

No change is authorised by this audit to the following:

- Retouch & Styling — **KES 700**.
- Sisterlocs Retie — **KES 1,500**.
- Artificial Locs Installation — **KES 3,500 fixed**; do not append “+”.
- No public braiding or nail-care offers; no shaving.
- An enquiry is not a booking. Availability and final terms are agreed directly.
- **ONLY NAKEBUSEN TRANSACTS.** WARENA remains technical capability, not a second checkout.
- IKAI remains separate reflective-computing research and is not added to the public page by this change.
- GENJE ZA WARENA remains the creative-practice identity.
- Contact, location and service scope remain governed by the public facts register and service catalogue.

**Payment freeze:** The approved M-PESA Buy Goods instructions, Till, account/merchant name, payment safety wording, footer layout and voluntary-support separation are outside this change and must remain byte-for-byte unchanged in the relevant HTML region.

## 6. External standards cross-check

- **WCAG 2.2:** Use the current W3C Recommendation as the test basis for reflow, focus visibility, focus not obscured, target size, language of page/parts and contrast. The source changes here do not prove conformance; rendered browser and assistive-technology testing remains necessary. https://www.w3.org/TR/WCAG22/
- **Google Search Central — Title links:** Google may derive title links from the document title, visible main heading, prominent page text and other sources. Keeping the H1 aligned with the actual primary service helps avoid conflicting title signals; Google controls final title-link generation and recrawl timing. https://developers.google.com/search/docs/appearance/title-link
- **Content design:** Keep the first screen oriented around the visitor's task—what service, where, what price and how to enquire—before explaining internal brand architecture. Existing repository research links to GOV.UK and ONS user-needs guidance.

## 7. Acceptance checks

### Source-level checks
- One H1 containing “Loc care in Eldoret.”
- The hero proposition and CTA match the current approved English copy.
- The three published prices remain exact: KES 700, KES 1,500 and KES 3,500, with no plus signs or starting-price language.
- Hero price panel has an opaque forest background.
- No new JavaScript, framework, remote font, analytics, tracker, third-party runtime or unapproved imagery.
- EN/SW content remains present and correctly language-tagged.
- Footer payment and support content is unchanged.
- Dependency-free publication tests pass.

### Manual checks still required
- Android Chrome and desktop browser at 320, 360, 390, 430, 760, 1024 and 1440 CSS px.
- 200% and 400% zoom/reflow, portrait and landscape.
- Keyboard-only navigation, focus visibility and floating-dock obstruction.
- TalkBack or another screen reader for landmarks, headings, language selector and FAQ disclosures.
- Actual text/control contrast in both light and dark system themes.
- Reduced-motion and reduced-transparency preferences.
- WhatsApp, telephone, email and map handoff on a real mobile device.
- Live Pages deployment commit and rendered page inspection.

## 8. Release rule

A passing source test is not visual QA. A merged commit is not proof of a successful Pages deployment. Record the workflow's build/deploy result and inspect the live page before marking this change **Released**.


## Follow-up decision — exact published prices

**User instruction:** Remove the plus sign from every published price and improve the page design and copy.

**Implementation rule:** Display Retouch & Styling at **KES 700**, Sisterlocs Retie at **KES 1,500**, and Artificial Locs Installation at **KES 3,500**. Do not describe any of these as a starting price or use “from” language. These are the exact published prices for the listed service scopes. If a customer requests additional work or materials outside the listed scope, explain and obtain agreement before proceeding. Keep this distinction consistent in English, Kiswahili, the hero panel, service cards, FAQ, README and regression tests.
