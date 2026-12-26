# NAKEBUSEN Page Experience Refinement

**Date:** 2 December 2026  
**Status:** Implementation proposal in PR #241; release remains gated on automated and manual verification.  
**Scope:** Header, hero, navigation, service content, language parity, international metadata, ecosystem context and footer.

## Strategic test

The first screen must answer, within seconds:

1. What is this? Loc care.
2. Where? Eldoret Town, Kenya.
3. What can I choose? Three clearly named services.
4. What will it cost? KES 700, KES 1,500, KES 3,500 — each fixed for its listed scope.
5. What next? Start a direct WhatsApp enquiry.

The wider practice is secondary context. The page must not become a general portfolio, technology catalogue or unlaunched Beauty/Movement marketplace.

## Copy system

- **Hook:** Your locs are personal. Your care should be too.
- **H1:** Loc care in Eldoret.
- **Proposition:** Whether you need routine maintenance, a Sisterlocs retie or artificial locs, we begin with your locs, your preferences and the work involved.
- **Action:** Compare the services and KES prices; enquire to check suitability, availability, scope and total.
- **Sinker:** Clear advice. Agreed scope. Your decision before we begin.

The Kiswahili version is authored in parallel. It is not represented as independently certified translation.

## Navigation and content

Desktop masthead: LOC CARE · DIGITAL · GENJE · CONTACT.  
Mobile dock: LOCS · DIGITAL · CONNECT.

The WARENA section describes engineering capability without promising availability. GENJE is presented as creative practice. A single link routes interested readers to the canonical Beauty × Movement framework in FELOH Corpus. IKAI remains absent from the commercial homepage offer; its current R&D proposition is documented in the canonical architecture.

## Localisation and internationalisation

- English default; Kiswahili alternate.
- Per-block lang attributes; en_KE and sw_KE social metadata.
- Kenyan shillings (KES), Eldoret locality and +254 international telephone/WhatsApp format.
- No currency conversion, invented international service coverage, or separate language URLs.
- Map link is an owner-supplied orientation reference; shop entrance remains unverified.

## Design direction

Retain the established forest/near-black/ivory/clay/ochre system, editorial serif display type, legible system sans body text and restrained monospace metadata. Keep the technical terminal motif as a supporting signature—not the dominant beauty experience. The hero hook gains visual hierarchy; service information remains easy to compare; desktop and mobile navigation remain distinct.

## Safeguards

- Preserve only the three approved public loc-care services.
- All three listed prices are fixed for their service scopes: Retouch & Styling KES 700; Sisterlocs Retie KES 1,500; Artificial Locs Installation KES 3,500.
- Nail care remains a private enquiry, not a public offer. NAKEBUSEN does not offer braiding.
- An enquiry is not a booking.
- Manual payment instructions are for agreed NAKEBUSEN services only. Independent-work correspondence is non-financial; no separate support payment route exists.
- No checkout, STK push, automatic payment verification, analytics, tracking, remote fonts, JavaScript runtime or framework.
- Do not publish unapproved client imagery, testimonials, opening hours, certifications or map claims.

## Verification still required

- Run python -m unittest discover -s tests -v against the PR checkout.
- Validate HTML structure, duplicate IDs, local assets and all internal fragments.
- Review 320px, 375px, tablet, laptop and wide desktop widths.
- Review English and Kiswahili in both language states, keyboard operation and screen-reader reading order.
- Review contrast, reduced motion, reduced transparency, focus visibility and safe-area behaviour.
- Test WhatsApp, telephone, email and map handoff.
- Inspect the actual GitHub Pages deployment after merge; source checks are not deployment evidence.
