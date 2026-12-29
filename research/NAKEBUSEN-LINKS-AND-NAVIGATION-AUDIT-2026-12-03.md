# NAKEBUSEN — Links and Navigation Audit

**Date:** 3 December 2026  
**Repository:** donfelohke/donfelohke.github.io  
**Scope:** Page navigation, fragment destinations, customer journey, external links, language parity and documentation consistency.

## Findings on the pre-revision page

1. The masthead and mobile dock promoted WARENA as a primary destination before the customer had completed the NAKEBUSEN service journey.
2. GENJE appeared in the desktop masthead even though it is an extended identity destination.
3. The WARENA capability section appeared before visit/contact, interrupting the loc-care journey.
4. The page lacked a distinct final WhatsApp conversion section after visit/contact.
5. The hero used “Loc care in Eldoret.” rather than the approved expression “Your locs. Your way.”
6. The Artificial Locs description suggested an open-ended preferred length/style discussion, conflicting with the approved fixed KES 3,500 mid-back package.
7. The footer repeated location and contact information already present in the visit section.
8. docs/NAV-STRUCTURE.md and docs/WEBCOPY.md retained the older navigation and hero architecture.
9. Existing source tests validated fragments but did not enforce the HOOK → LINE → SINKER order, the extended-identity boundary or the exact Artificial Locs package scope.

## Revised navigation contract

### Desktop
- SERVICES → `#services`
- HOW IT WORKS → `#process`
- VISIT → `#visit`
- ENQUIRE → `#enquire`

### Mobile
- SERVICES → `#services`
- PROCESS → `#process`
- ENQUIRE → `#enquire`

### Page order
HOOK (hero) → LINE (services → approach → process → FAQ/trust → visit/contact) → SINKER (final WhatsApp enquiry) → extended identity (WARENA → Don Feloh → GENJE ZA WARENA) → footer.

## Link destination register

| Destination type | Canonical target | Purpose / control |
|---|---|---|
| WhatsApp | `https://wa.me/254719635415` | Primary enquiry |
| Telephone | `tel:+254719635415` | Secondary contact |
| Email | `mailto:mela9ine@proton.me` | Secondary contact |
| Maps | Owner-supplied `https://maps.app.goo.gl/wAYL1wGaq2jzgAtz7?g_st=ac` | Orientation only; shop entrance not verified |
| WARENA | `https://github.com/donfelohke/WARENA-Digital-Digital` | Extended identity / engineering |
| GENJE | `https://github.com/donfelohke/GENJE-Digital-Natives` | Extended identity / creative practice |
| FELOH Corpus | Canonical Beauty × Movement architecture document | Extended ecosystem context |
| X | `https://x.com/donfelohke` | Founder social profile |
| GitHub | `https://github.com/donfelohke` | Founder code/profile |

Service-specific WhatsApp links must retain accurate, scope-specific message text. The Artificial Locs link must describe the KES 3,500 mid-back package, not unrestricted length choice.

## Validation requirements

- Parse all IDs and local fragment hrefs; reject duplicate IDs and unresolved anchors.
- Validate local asset paths against repository files.
- Review every external destination for correct owner, project, purpose and redirect/availability.
- Test telephone, WhatsApp, email and Maps handoff on a real device.
- Check desktop and mobile navigation destinations and visible focus.
- Check both English and Kiswahili states, including CTA text and service package terms.
- Confirm the navigation order and page landmarks with keyboard and screen reader.
- Source validation is not browser QA or proof of live deployment.

## Source-level checks performed on the revision branch

- 25 unique HTML IDs; no duplicate IDs.
- All local fragment links resolve to an existing ID.
- One page-level H1; no script tags.
- The customer-facing section order matches HOOK → LINE → SINKER → extended identity.
- The three external GitHub project/document destinations (WARENA, GENJE and the FELOH Corpus architecture document) resolve to existing repository files through the connected GitHub source.
- The site icon and stylesheet paths exist in the repository.

## Known verification boundary

This source-level review records the configured destination URLs and checks internal fragments. It does not establish that Google Maps resolves to the exact shop entrance, that social profiles are currently active, that external repositories are available to every visitor, or that WhatsApp/telephone/email handoffs work on every device. Those require live destination and device testing.
