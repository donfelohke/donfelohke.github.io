# Website Navigation Contract

**Status:** Revised proposal · 3 December 2026  
**Principle:** NAKEBUSEN customer journey first; wider ecosystem after the final enquiry action.

## Primary desktop navigation

| Label | Destination | Purpose |
|---|---|---|
| SERVICES | `#services` | Compare loc-care services and fixed prices |
| HOW IT WORKS | `#process` | Understand enquiry, agreement and appointment steps |
| VISIT | `#visit` | Location, arrival guidance and contact routes |
| ENQUIRE | `#enquire` | Final WhatsApp conversion section |

The masthead contains the NAKEBUSEN wordmark, a restrained WARENA POWERED endorsement and EN / SW language controls. Do not place WARENA, GENJE or founder identity in the primary customer navigation.

## Mobile dock

Exactly three destinations:

- SERVICES → `#services`
- PROCESS → `#process`
- ENQUIRE → `#enquire`

The mobile dock is the primary small-screen navigation. The desktop masthead navigation is hidden at the mobile breakpoint. Keep touch targets at least 44 CSS pixels and account for device safe areas.

## Page information architecture

1. **HOOK — Hero** → `#home`: NAKEBUSEN · LOCS · ELDORET, KENYA; “Your locs. Your way.”; “Beautiful roots. Personal care.”; service summary, fixed prices and primary WhatsApp CTA.
2. **LINE — Services** → `#services`: Retouch & Styling, Sisterlocs Retie and Artificial Locs Installation.
3. **LINE — Approach** → `#approach`: Black Beauty · Loc Culture · Craft; personal expression and respectful care.
4. **LINE — Process** → `#process`: enquire, agree scope/price/availability, confirm appointment.
5. **LINE — Trust** → `#service-faq`: service boundaries, package details, enquiry/booking distinction, home visits and photo consent.
6. **LINE — Visit** → `#visit`: Eldoret location, owner-supplied map reference, arrival caveat, WhatsApp, telephone and email.
7. **SINKER — Final enquiry** → `#enquire`: one decisive WhatsApp conversion action and explicit enquiry-not-booking disclosure.
8. **AFTER THE SINKER — Extended identity:** WARENA → `#code`; Don Feloh → `#don-feloh`; GENJE ZA WARENA → `#genje`; then footer, manual service-payment safeguards and voluntary support.

The wider ecosystem must not interrupt the NAKEBUSEN service and conversion journey. Keep IKAI out of the public service offer. WARENA and GENJE remain distinct practices, introduced after the final NAKEBUSEN enquiry section.

## Anchor and link rules

- Every in-page navigation destination must resolve to exactly one element ID.
- Avoid duplicate IDs and stale fragment links.
- Use descriptive labels; avoid generic “click here”.
- Keep service-specific WhatsApp messages accurate to each service's approved scope.
- The Artificial Locs Installation enquiry must refer to the fixed KES 3,500 mid-back package, not imply unrestricted length or a negotiable package.
- Use `https://wa.me/254719635415`, `tel:+254719635415` and `mailto:mela9ine@proton.me`.
- The Google Maps link is an owner-supplied orientation reference. Do not describe it as a verified shop entrance or substitute another map pin without owner verification.
- External ecosystem links belong after the SINKER. Use canonical project repositories and the current FELOH Corpus architecture document.
- Do not introduce social links, contact routes, map pins or project URLs without checking the destination.

## Language and accessibility

- English is the default document language; Kiswahili is an alternate authored language.
- Every translated content block has its own `lang` attribute.
- Navigation labels, CTA labels, FAQ, service scope, contact instructions and footer safeguards must remain available in both language states.
- Native radio controls and CSS switch language visibility; no JavaScript runtime.
- Inactive language content must remain hidden from the accessibility tree.
- Retain semantic landmarks, one page-level H1, visible keyboard focus, skip link, native anchors, 44px-class touch targets, reduced-motion support, reduced-transparency fallbacks and safe-area spacing.

## Commercial boundary

**ONLY NAKEBUSEN TRANSACTS.** The website is an enquiry interface, not a booking engine or payment gateway. An enquiry is not a confirmed booking. Manual M-PESA service payments remain distinct from voluntary support. Do not imply online checkout, STK push, automatic payment verification or a confirmed appointment.
