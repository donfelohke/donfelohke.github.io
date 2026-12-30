# FELOH Flagship — Editorial, Conversion & Route Audit

**Review date:** 30 December 2026  
**Scope:** 13 HTML preview routes, shared header/navigation, conversion path, commercial journey, metadata and translation hand-off.  
**Review type:** Source and implementation review. Browser acceptance is automated; this is not a substitute for manual user testing.

## Executive assessment

The flagship has a coherent editorial premise: one founder-authored public gateway, five institutions with distinct mandates, evidence-led work records and one commercial operator. The site should not become a salon landing page with an institutional portfolio bolted on, nor a portfolio that hides the customer path.

The conversion model is therefore dual-path:
- **FELOH portfolio:** selected work, research and institutional mandates remain visible and easy to explore.
- **NAKEBUSEN customer path:** service and price discovery, direct enquiry, owner confirmation, then travel/payment only after scope is agreed.

The homepage now gives both paths explicit entry points and places published NAKEBUSEN prices immediately after the hero. The institutional proof and five-institution architecture remain directly below that pathway.

## Cross-route editorial rules

1. Keep founder-authored narrative in first person: I preserve, I build, I research, I create, I operate.
2. Describe the institutions in their own institutional voice; do not turn the founder's About page into a third-person biography.
3. Keep the five canonical institutions distinct:
   - Black-Afrika — Research & Knowledge Preservation.
   - WARENA-Digital — Engineering & Technology.
   - GENJE-Digital-Natives — Creative Expression.
   - IKAI-Reflective-Computing — Research & Experimentation.
   - NAKEBUSEN-The-Black-Pearl — Commercial & Cultural Expression.
4. Gallery is a shared rights/provenance support layer, not a sixth institution.
5. Grace = NAKEBUSEN; Grit = WARENA; Glory = GENJE/GENJEness. This expression triad does not replace the five institutional mandates.
6. Only NAKEBUSEN transacts. No other institution is a payment destination.
7. Preserve distinctions between research, proposal, programme architecture, implemented tool, prototype and live operation.
8. Do not invent opening hours, entrance details, availability, guaranteed walk-ins or home visits.
9. Keep English as the source language until Kiswahili route parity, human review and owner approval are complete.

## Route-by-route review

| Route | Primary job | Review finding and direction | Status |
|---|---|---|---|
| `index.html` | Public gateway and choice of pathway | Retain the proposition “I preserve what matters. I build what comes next.” Keep the FELOH work CTA and add a direct NAKEBUSEN services/prices path. The new price strip makes all three published prices visible without removing the proof cards or five-institution list. | Updated |
| `ecosystem.html` | Explain institutional architecture | Five mandates and repository links are clear. Keep Gallery explicitly in a supporting role. Maintain the “only NAKEBUSEN transacts” boundary near the institutional list. | Editorially sound |
| `practices.html` | Preserve legacy URL continuity | Keep this as a concise compatibility page that points visitors to the canonical Ecosystem page. Do not duplicate the full institution descriptions or create a competing taxonomy. | Editorially sound |
| `about.html` | Founder orientation and principles | First-person voice, ROOTED · SOVEREIGN · OPEN, and Grace/Grit/Glory are distinct. Keep the first-person narrative; avoid repeating the same institutional explanations already given on Ecosystem. | Editorially sound |
| `work.html` | Demonstrate work with evidence | The page is deliberately status-rich. Preserve limitations beside claims, and keep programme architecture separate from implemented tools and deployed capabilities. Search description shortened to within the 155-character target. | Updated |
| `research.html` | Explain research questions, methods and standards | Strong programme hierarchy and uncertainty discipline. Maintain the four research domains and evidence rules; use subheads and short paragraphs rather than compressing the research into marketing claims. | Editorially sound |
| `contact.html` | Route professional and commercial enquiries | Preserve separate F3L0H institutional/professional and NAKEBUSEN commercial paths. Keep enquiry/appointment/payment safeguards close to the NAKEBUSEN actions. | Editorially sound |
| `black-afrika.html` | Research and knowledge-preservation mandate | Preserve Before Africa · Africa Today · Becoming Africa, evidence standards and the distinction between governance proposals and ratified legal institutions. | Editorially sound |
| `warena.html` | Engineering and technology mandate | Preserve local-first, reproducible, repairable and libre-first principles. Keep implementation evidence and explicit limits visible; do not imply an operating service or hardware deployment. | Editorially sound |
| `genje.html` | Creative-expression mandate | Preserve GENJE ZA WARENA and distinguish creative authorship from technical responsibility. Rights, consent, provenance and publication approval remain explicit. | Editorially sound |
| `ikai.html` | Research and experimentation mandate | Preserve human agency, privacy, data minimisation and experiment-specific evidence. Keep the Akai/Ikai/Ekai founder-provided linguistic note explicitly unverified. | Editorially sound |
| `nakebusen.html` | Service selection, pricing and enquiry | All three service names and published prices remain visible. The page now explains the three-step enquiry/confirmation journey, preferred timing prompt, extra-work approval and the distinction between payment and booking. Payment safeguards remain intact. | Updated |
| `visit.html` | Help a customer plan arrival and confirm a visit | Keep Eldoret location caveats, owner-supplied map pin and no-invented-hours policy. The page now links back to services/prices and marks NAKEBUSEN as the active parent navigation item. | Updated |

## Homepage conversion hierarchy

1. **Hero:** preserve the institutional proposition and a concise description of the work.
2. **Two clear routes:** “Explore FELOH work” and “NAKEBUSEN · Services & prices”.
3. **Commercial quick path:** three published prices, Eldoret context, enquiry and confirmation language.
4. **Proof:** four selected work records with explicit project status and source links.
5. **Institutional architecture:** all five institutions, each with its own mandate.
6. **Orientation and expression triad:** keep the founder's principles and Grace/Grit/Glory distinction.
7. **Commercial detail and engagement:** full NAKEBUSEN details and professional collaboration routes remain available.

The commercial quick path must not displace the four proof records or the five-institution architecture. It is an additional route, not a replacement for the portfolio.

## NAKEBUSEN conversion and appointment sequence

1. Visitor sees the service names and KES prices before contacting the business.
2. Visitor selects the relevant service and uses the prefilled WhatsApp enquiry or calls.
3. Visitor provides a preferred day/time; suitability, scope, timing and total are agreed directly.
4. Any extra work requires prior approval.
5. NAKEBUSEN directly confirms the appointment. An enquiry is not an appointment.
6. Payment is handled only after scope and total are agreed. Verify Buy Goods merchant FELIX LWOVA and Till 3511456 before authorising. Payment does not confirm the appointment.
7. Visitor uses the owner-supplied map pin and confirms the final arrival cue before travelling.

Published prices remain:
- Retouch & Styling — KES 700.
- Sisterlocs Retie — KES 1,500.
- Artificial Locs Installation — KES 3,500; mid-back length, required materials included.

## Automated editorial and structure checks

- Exactly one H1 on each of the 13 routes.
- One active primary-navigation item per route.
- Title tags at or below 60 characters.
- Meta descriptions at or below 155 characters.
- All 13 route dictionaries are tracked against the exact English source blob revision.
- Five institutional names, Gallery's support-layer role and the commercial boundary are protected by glossary regression tests.
- The route register retains all 13 routes and their editor/owner approval state.

## Remaining human review

The source review does not certify natural Kiswahili, customer comprehension, screen-reader usability or physical-device behaviour. These remain explicit release gates:
- Fluent Kenyan Kiswahili editor: review every visible string, metadata field, accessible name, service/payment instruction and glossary term.
- Owner: approve brand terminology, service scope, location wording, prices, merchant/Till and appointment safeguards.
- Manual TalkBack test on a real Android device.
- Manual NVDA test on Windows with Firefox and Chromium-based browser.
- Real-device layout, touch, zoom, orientation and safe-area checks.
- Record device/browser/AT versions, date, tester, result and defects before marking a gate passed.

**Release rule:** No language toggle, Kiswahili publication, PR merge or production deployment is implied by this audit. The preview remains isolated until all required gates are evidenced.


## Benchmark-led second design and content pass — 30 December 2026

### Comparative principles adopted

| Reference class | Borrow | Do not copy |
|---|---|---|
| L’Oréal and global beauty groups | Brand architecture, coherent divisions, consistent brand navigation and clear commercial pathways | Enterprise-scale campaign imagery, corporate language or an implied scale the practice does not have |
| Specialist loc-care and beauty services | Service clarity, price transparency, customer reassurance, direct enquiry and booking safeguards | Generic salon templates, unsupported claims, fabricated testimonials or stock imagery |
| Independent engineering and creative portfolios | Curated work, case-study structure, source links, contribution, status, constraints and outcomes | Decorative project grids, unverified client logos, inflated capability claims or repository links presented as outcomes |

### Route-level quality criteria

| Route | Primary acceptance question |
|---|---|
| Home | Can a new visitor understand FELOH, choose the portfolio or NAKEBUSEN path, and see credible proof without scrolling through institutional detail first? |
| Ecosystem | Can the visitor distinguish all five institutions, their mandates and the Gallery support layer without inventing a sixth institution? |
| Practices | Does the legacy URL preserve continuity and direct visitors to the canonical ecosystem page without creating a competing taxonomy? |
| About | Does the first-person account explain the founder's principles without repeating the full ecosystem page? |
| Work | Does every selected record distinguish programme, research, implemented tool, prototype and live operation, with direct source evidence? |
| Research | Are questions, methods, evidence standards, uncertainty and research status explicit? |
| Contact | Are professional collaboration and NAKEBUSEN customer enquiries clearly separated? |
| Black-Afrika | Are knowledge preservation, Before Africa · Africa Today · Becoming Africa, evidence and governance boundaries clear? |
| WARENA | Are reproducibility, local control, libre software, implementation evidence and limits clear? |
| GENJE | Are creative expression, GENJE ZA WARENA, rights, consent and publication status distinct from technical claims? |
| IKAI | Are research questions, privacy, consent, data minimisation and experimental status explicit? |
| NAKEBUSEN | Can a customer compare services and prices, understand scope, enquire, receive confirmation and verify payment safeguards? |
| Visit | Can a customer plan arrival without being misled about the exact entrance, hours or availability? |

### Changes made in this pass

- Strengthened visual distinction between portfolio records and surrounding explanatory copy.
- Made project status paragraphs more scannable without converting the page into a generic card grid.
- Increased the typographic distinction between institutional names, mandate labels and repository links.
- Clarified service-price presentation and the appointment sequence through spacing, hierarchy and restrained surfaces.
- Standardised long-form reading measure, heading balance and callout rhythm.
- Kept the no-image, no-framework, no-remote-font and no-tracking constraints intact.
- No English source strings or route markup were changed in this styling-only tranche; translation source revisions and inventory selectors therefore remain unchanged.

### Devil's-advocate findings still open

1. The homepage proposition is memorable but abstract. Test it with first-time visitors; do not replace it with a generic corporate slogan without evidence.
2. The selected work page is an evidence register, not yet a complete outcome-led portfolio. Add a fuller case study only when contribution, source, status and outcome can be substantiated.
3. The five-institution system is differentiated but cognitively demanding. Keep the homepage overview concise and route deeper explanation to the ecosystem page.
4. NAKEBUSEN is deliberately text-first. The absence of imagery must be compensated by precise service scope, clear process and authentic evidence; never fabricate customer results.
5. A visually active EN/Kiswahili draft control does not satisfy bilingual release. All source units, semantic equivalence, metadata, accessible names, route dictionaries and human review remain required.

### Acceptance boundary

This pass is a design/content refinement on the isolated preview branch. It does not authorise merge, root-site replacement, production sitemap publication or deployment. Browser, accessibility, bilingual, business-owner and migration gates remain independent.



## Homepage composition pass — 30 December 2026

### Change

The desktop homepage hero now uses a two-column editorial composition: the core proposition occupies the primary column; the supporting explanation, portfolio/services pathways and appointment boundary occupy the secondary column. The orientation markers remain a full-width close to the hero. Tablet and mobile layouts retain a sequential single-column reading order.

The quick-path price cards and five-institution navigation receive clearer interaction feedback. Reduced-motion preferences remain respected. No copy, route markup, translation source units, business data, production files, images, external fonts or tracking were added or changed.

### Review question

Does a first-time visitor identify the founder's work, the NAKEBUSEN commercial route and the evidence-led portfolio without mistaking the institutional architecture for one undifferentiated business? Verify through desktop and narrow-screen browser acceptance; visual polish alone is not acceptance evidence.
