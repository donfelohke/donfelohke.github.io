# Root migration map and release protocol

This is a migration candidate only. The root website and the active Pages publishing configuration remain unchanged until explicit owner approval.

## Existing public routes that must survive

| Existing route | Flagship destination / compatibility treatment | Requirement |
|---|---|---|
| `/` / `index.html` | Flagship homepage | Keep canonical root URL |
| `about.html` | Flagship `about.html` | Preserve path |
| `nakebusen.html` | Flagship `nakebusen.html` | Preserve path; commercial schema belongs here |
| `practices.html` | Legacy URL alias presenting the five canonical institutions; detailed map at `ecosystem.html` | Preserve path; do not treat “practices” as a competing institutional taxonomy |
| `work.html` | Flagship `work.html` | Preserve path |
| `research.html` | Flagship `research.html` | Preserve path |
| `visit.html` | Flagship `visit.html` | Preserve path and owner-supplied map destination |

## Canonical identity rules

- The five institutions are Black-Afrika, WARENA-Digital, GENJE-Digital-Natives, IKAI-Reflective-Computing and NAKEBUSEN-The-Black-Pearl.
- Grace / Grit / Glory is a separate expression triad: Grace = NAKEBUSEN; Grit = WARENA; Glory = GENJE / GENJEness. It is not a list of institutions.
- Gallery is a shared creative-asset rights and provenance layer, not a sixth institution.
- Only NAKEBUSEN is a commercial transaction destination. WARENA is engineering capability; IKAI is research and experimentation; GENJE is creative expression; Black-Afrika is research and knowledge preservation.

## New routes

- `ecosystem.html` — institutional overview.
- `contact.html` — professional and institutional contact, separated from NAKEBUSEN enquiries.
- `black-afrika.html` — research and knowledge preservation.
- `warena.html` — engineering and technology.
- `genje.html` — creative expression.
- `ikai.html` — research and experimentation.

## Canonical and sitemap rules

1. Preview pages use `https://donfelohke.github.io/preview/...` canonicals while isolated.
2. The candidate root sitemap in `sitemap-root-migration.xml` lists only final root URLs. Do not publish it while the preview is under `/preview/`.
3. At migration, update every canonical URL, Open Graph URL, WebSite URL and HairSalon URL from the preview namespace to the root route.
4. Keep `robots.txt` pointing at `https://donfelohke.github.io/sitemap.xml`; replace sitemap contents only in the approved migration commit.
5. Do not add preview URLs to the production sitemap or request indexing of the preview.
6. Add `hreflang` only after every public page has complete, equivalent English and Kiswahili content, stable language URLs and human-reviewed translation. Do not declare a language alternate that does not exist.
7. Preserve all old route paths. If a route is ever retired, use a deliberate permanent redirect and verify inbound links before removing it.

## Structured data

- `index.html`: WebSite identity only.
- `nakebusen.html`: HairSalon with verified public contact, locality, service offers and prices.
- Do not represent FELOH as a registered legal entity or invent a street address, opening hours, rating, reviews or geo-coordinates.
- Do not place commercial LocalBusiness schema on Black-Afrika, WARENA, GENJE, IKAI or the general FELOH pages.
- When root migration is approved, update structured-data URLs in the same commit as canonical metadata.

## Existing root-site source of truth used for this preview

The current root website records:
- Phone / WhatsApp: +254 719 635 415.
- Professional email: mela9ine@proton.me.
- NAKEBUSEN destination: Malel · Eldoret–Kapsabet / Kisumu Road (C39), Eldoret Town, Uasin Gishu County, Kenya.
- Owner-supplied map pin: https://maps.app.goo.gl/iPBc4XQnNwXvuC2w8?g_st=ac.
- Approved M-PESA payment details: merchant FELIX LWOVA; Till number 3511456. Do not use “Buy Goods” in customer-facing copy.
- Retouch & Styling: KES 700.
- Sisterlocs Retie: KES 1,500.
- Artificial Locs Installation: KES 3,500; mid-back length, required materials included.

The exact shop entrance, opening hours and immediate availability are not independently verified. Nearby landmarks are not treated as entrance confirmation. The map pin is an owner-supplied destination, not independent proof of the precise entrance.

## Required before migration

- Complete English/Kiswahili parity on every route, including navigation, forms, metadata, structured data and accessibility labels.
- Independent fluent Kiswahili editorial review and recorded approval.
- Desktop and mobile browser acceptance with screenshots and issue log.
- Keyboard-only and screen-reader testing with at least one real assistive technology.
- Automated accessibility scan plus manual WCAG 2.2 AA review. Do not claim conformance based on automated scans alone.
- Re-check all external repository links and all business contact/payment details.
- Validate sitemap XML, canonicals, structured data and every legacy route on the actual root deployment.
- Owner approval of the final migration diff and Pages publishing workflow.
