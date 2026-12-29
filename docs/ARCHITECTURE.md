# FELOH Public Website Architecture

**Status:** Current seven-page architecture · 29 December 2026  
**Public URL:** https://donfelohke.github.io/  
**Runtime:** Static HTML and local CSS, with minimal progressive JavaScript for the homepage EN/SW customer-language toggle.

## Purpose and hierarchy

The website is the public front door for the FELOH ecosystem. It preserves the established NAKEBUSEN customer journey while making FELOH authorship, research, engineering, creative practice and source records easier to discover.

- **FELOH** is the overarching authorship, research direction and shared governance identity.
- **Black-Afrika** — Research & Knowledge Preservation.
- **WARENA-Digital** — Engineering & Technology.
- **GENJE-Digital-Natives** — Creative Expression.
- **IKAI-Reflective-Computing** — Research & Experimentation.
- **NAKEBUSEN-The-Black-Pearl** — Commercial & Cultural Expression.
- **FELOH Corpus** is shared doctrine, terminology, evidence and governance; it is not a sixth specialist practice.
- **Gallery** governs asset provenance, rights, consent, attribution and publication approval.

**GRACE = NAKEBUSEN · GRIT = WARENA · GLORY = GENJE.** This triad describes three central expressions; it does not replace the five-repository architecture.

**ONLY NAKEBUSEN TRANSACTS commercially.** Other research, engineering and creative engagement routes are non-financial correspondence.

## Page map

| Route | Page responsibility | Primary action |
|---|---|---|
| `/` | NAKEBUSEN-first public entry, then FELOH discovery and portfolio | Enquire on WhatsApp / view services |
| `/about.html` | Authorship, worldview, five identities and governance | Explore practices |
| `/nakebusen.html` | Service scope, published prices, payment safeguards | Enquire about a service |
| `/practices.html` | Five canonical domains and operating boundaries | Inspect specialist sources |
| `/work.html` | Source-led portfolio and work maturity | Open repositories |
| `/research.html` | Research programmes, methods, evidence and maturity | Inspect research records |
| `/visit.html` | Eldoret location, contact and appointment safeguards | Call / WhatsApp / directions |

## Editorial and design system

The established designcopy remains the foundation: customer-first editorial composition, Beautiful Roots / Considered Loc Care, restrained glass-terminal navigation, text-first presentation, clear prices and scope, independent floating actions and the five-action dock.

The additive page-refinement layer improves reading rhythm, page hierarchy, navigation clarity, focus visibility, reduced-transparency fallbacks and responsive consistency. It must not replace or flatten the existing designcopy layers.

The public site remains image-free. No stock photography, fabricated gallery, remote fonts, CDN, analytics, tracking pixels or third-party UI runtime.

## Commercial and operational facts

- Retouch & Styling — KES 700.
- Sisterlocs Retie — KES 1,500.
- Artificial Locs Installation — KES 3,500; mid-back length and required materials included.
- NAKEBUSEN does not offer braiding.
- Operating base: Eldoret Town, Uasin Gishu County, Kenya. Lodwar/Kanamkemer is origin and heritage, not a current branch.
- Call / WhatsApp: +254 719 635 415.
- Manual M-PESA merchant: FELIX LWOVA; Till 3511456.
- Exact entrance and opening hours are not verified.
- An enquiry is not a booking. Payment does not confirm an appointment.

The NAKEBUSEN enterprise source of truth controls service names, prices and scope.

## Technical and release boundaries

- Seven public HTML routes plus a custom `404.html`.
- Static HTML/CSS; local assets only.
- The Pages workflow must stage every stylesheet referenced by the public HTML, including Research Atlas CSS.
- Every page must have one H1, a unique title and description, canonical URL, skip link, shared navigation and a valid primary landmark.
- All local links and fragment targets must resolve.
- Automated tests are necessary but do not replace browser, keyboard, screen-reader, mobile, contrast and deployed-artifact checks.
- English is the default. The homepage EN/SW toggle covers its translated customer-facing journey; subpage translation remains incomplete and must not be represented as full-site bilingual parity.

## Publication precedence

1. Specialist repository records for their own domain.
2. NAKEBUSEN enterprise source for service names, prices, scope and operating facts.
3. FELOH Corpus for shared identity, doctrine, evidence and governance.
4. This architecture for page hierarchy, navigation and technical boundaries.
5. Historical design proposals for provenance only; they do not override the current implementation.
