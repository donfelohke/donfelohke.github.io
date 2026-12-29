# FELOH Public Platform Architecture

**Status:** Current seven-page architecture · refinement proposed in PR #399 · 29 December 2026  
**Public surface:** https://donfelohke.github.io/  
**Runtime:** Seven static HTML routes, local CSS and minimal progressive JavaScript for the homepage EN/SW toggle; no application framework or remote runtime.

## Purpose

The website is the primary public front door for FELOH. It introduces the author and worldview, explains the distinct practices, connects ideas with research and projects, and offers context-sensitive routes for clients, collaborators, contributors, researchers and partners.

It is an editorial–ecosystem hybrid: intellectual depth with clear project discovery and practical conversion. It is not a GitHub mirror, corporate brochure, marketplace, CRM, booking engine or universal checkout.

## Identity and hierarchy

FELOH is the overarching authorship, research direction and shared governance identity. It connects distinct specialist bodies of work without absorbing their subject authority.

| Canonical repository identity | Domain |
|---|---|
| **Black-Afrika** | Research & Knowledge Preservation |
| **WARENA-Digital** | Engineering & Technology |
| **GENJE-Digital-Natives** | Creative Expression |
| **IKAI-Reflective-Computing** | Research & Experimentation |
| **NAKEBUSEN-The-Black-Pearl** | Commercial & Cultural Expression |

- **GRACE = NAKEBUSEN · GRIT = WARENA · GLORY = GENJE.** This triad expresses three central pillars; it is not the complete repository map.
- **FELOH Corpus** — shared identity, terminology, doctrine, evidence standards, research governance and cross-project navigation; not a sixth specialist practice.
- **Gallery** — asset provenance, rights, consent, attribution and publication governance.
- **ONLY NAKEBUSEN TRANSACTS commercially.** Independent engineering, research and creative correspondence is non-financial.
- WARENA enables. GENJE embodies. NAKEBUSEN grounds. FELOH generates. IKAI reflects. Black-Afrika researches and preserves knowledge.


## Narrative and page hierarchy

The public experience retains the working NAKEBUSEN-first entry while making the wider FELOH ecosystem easier to understand and inspect.

1. Floating identity: NAKEBUSEN · The Black Pearl · Grace · Grit · Glory; F3L0H · @donfelohke · #HisGenjeness; direct call, homepage language control and Powered by WARENA.
2. Primary navigation: Home, About, NAKEBUSEN, Practices, Work, Research, Visit & contact.
3. Homepage hero: **Beautiful Roots.** A clear loc-care proposition, direct WhatsApp enquiry and service/price path.
4. Homepage service catalogue: the three published NAKEBUSEN services, exact scope, prices and approval safeguards.
5. Homepage visit information: Malel / Eldoret destination pin, directional context and exact-entrance caveat.
6. Homepage portfolio and research discovery: founder-led work, source links and maturity labels—not fabricated loc-care client examples.
7. Homepage repository directory: five canonical specialist identities plus FELOH Corpus, Gallery and founder profile.
8. Dedicated About page: authorship, worldview, triad, repository identities and governance.
9. Dedicated NAKEBUSEN page: specialist commercial information, service boundaries and payment safeguards.
10. Practices and Work pages: domain architecture, source-led portfolio, evidence and maturity.
11. Research Atlas: programmes, methods, evidence classes, limitations and traceable records.
12. Visit & Contact: location, call, WhatsApp, appointment safeguards and non-financial collaboration route.


## Editorial model

Ideas and perspectives lead to research and investigation; research informs projects and experiments; work generates new evidence and questions. These are connected content types, not isolated silos.

Public entries distinguish authored opinion, research findings, established practice positions, proposals, maturity and evidence. A repository is not automatically a released project.

## Visual system

- Charcoal/near-black foundation with warm ivory, muted jade, clay and restrained ochre/gold accents.
- Editorial hierarchy: expressive serif headings, legible sans-serif reading text and monospaced prices/metadata. Font stacks are local/system fallbacks; no remote font requests.
- Independent floating identity, navigation, call and language controls; restrained glass treatment is limited to navigation/identity surfaces.
- Service, payment and long-form content remain high-contrast and readable. Borders and cards are used only where they clarify grouping; they are not applied as a universal decoration.
- The text-first page uses no stock imagery or remote embeds. Real loc-care imagery requires provenance, rights and explicit consent.

## Runtime and trust boundaries

- Seven hand-authored public routes: `index.html`, `about.html`, `nakebusen.html`, `practices.html`, `work.html`, `research.html` and `visit.html`; a root `404.html` handles missing routes.
- Local stylesheets are layered: `site.css`, `designcopy-2026-12-29.css`, `multipage-2026-12-29.css`, page-specific Research Atlas CSS and the additive page-refinement layer.
- No application framework, package manager, generator, CMS, remote fonts, CDN, analytics, tracking pixels, remote embeds or third-party UI runtime.
- English is the default. The homepage has a local English/Kiswahili toggle for its translated customer-facing journey. Subpages remain English until translations are completed and reviewed; do not claim full-site bilingual parity.
- Native anchors, `details/summary`, telephone, email and WhatsApp links provide interaction. The language toggle makes no network request. It reads and writes the selected language in browser-local `localStorage`; this preference is not transmitted to a server.
- The website remains text-first and image-free: no photographs, stock imagery, fabricated gallery, decorative illustration or remote embeds. Functional interface icons are not portfolio imagery.
- No accounts, tracking, visitor profiling, CRM or collection of visitor data.
- No form, booking engine, calendar, checkout, STK push, payment API or automated payment confirmation.
- NAKEBUSEN customer enquiries and service transactions remain within NAKEBUSEN. Independent-work collaboration is non-financial.


## NAKEBUSEN commercial facts

- Retouch & Styling — KES 700 fixed.
- Sisterlocs Retie — KES 1,500 fixed.
- Artificial Locs Installation — KES 3,500 fixed; mid-back length and required materials included.
- NAKEBUSEN does not offer braiding. Nail care remains a private/on-demand enquiry, not a public headline offer or published price.
- Eldoret Town, Uasin Gishu County is the sole current operating base; Lodwar/Kanamkemer is provenance.
- Owner-supplied map pin: F743+R35 · Malel, Eldoret, Kenya · https://maps.app.goo.gl/iPBc4XQnNwXvuC2w8?g_st=ac. King's Square Apartments, OLVHT House and nearby businesses are directional references only; the exact NAKEBUSEN entrance remains unverified.
- Call / WhatsApp: +254 719 635 415; email: mela9ine@proton.me.
- Manual M-PESA payment: merchant name FELIX LWOVA; Till number 3511456. Customer-facing copy must not say “Buy Goods”.
- An enquiry is not a booking. Payment does not confirm an appointment.

The NAKEBUSEN enterprise service catalogue controls service names, prices and scope.

## Accessibility and release

Semantic landmarks, one H1, skip link, logical headings, visible focus, responsive reflow, large touch targets, reduced-motion and reduced-transparency support are requirements. Automated source checks do not replace manual browser, screen-reader, contrast, mobile and deployed-page acceptance.

A passing test is not proof of deployment. Pages artifact creation, manual deployment authorization, deployment result and post-deployment inspection are separate evidence stages.


## Navigation model — independent floating controls and mobile dock

The navigation uses independent, legible controls rather than one oversized universal bar:

- **Top-left identity:** Grace · Grit · Glory / NAKEBUSEN / The Black Pearl.
- **Central actions:** direct call, homepage EN/SW toggle and Powered by WARENA.
- **Top-right founder identity:** F3L0H / @donfelohke / #HisGenjeness.
- **Primary page navigation:** Home, About, NAKEBUSEN, Practices, Work, Research and Visit & contact.
- **Mobile dock:** five floating actions—Home, Services, Visit, Work and WhatsApp (icon-only).
- **Footer:** expanded links to services, practices, capabilities, work, research, source repositories and contact.

Navigation destinations are native anchors. The language control is local-only; fixed surfaces must retain visible focus, reduced-transparency fallbacks, safe-area spacing and scroll clearance. At narrow viewports and enlarged zoom, fixed controls must not obscure content or focused elements.


## Direct-call affordance — 19 December 2026

A compact circular telephone action sits beside the NAKEBUSEN / Powered by WARENA route in the floating header. It opens the device's native dialler using the verified public NAKEBUSEN contact number. The icon is labelled for assistive technology, retains a 44px+ touch target, has visible focus, and includes reduced-transparency and forced-colors fallbacks. It does not create a booking or bypass the human-confirmation process. WhatsApp remains the alternative enquiry route within the NAKEBUSEN service section.


## Independent-work support and collaboration boundary — 29 December 2026

The public site must distinguish voluntary support for independent works from NAKEBUSEN service sales, bookings and payments. The current site does not yet expose a verified independent-work contribution destination. Do not route such contributions to the NAKEBUSEN merchant name or Till; do not publish a payment CTA until a separate recipient and payment destination have been explicitly confirmed. Until then, the route is correspondence and collaboration only. **ONLY NAKEBUSEN TRANSACTS commercially.**


## Page-refinement release note · 29 December 2026

PR #399 proposes an additive page-refinement layer, canonical five-repository copy across About / Practices / Work, a corrected homepage repository directory, a custom 404 page and cross-page publication tests. The existing NAKEBUSEN-first customer journey and established designcopy stylesheets are retained. Automated checks have passed on the reviewed PR head; browser/device, keyboard/screen-reader, contrast and deployed-artifact acceptance remain outstanding. The live site is not changed until the PR is reviewed and merged.
