# FELOH — Navigation & Information Structure

**Version:** 4.0 · 19 December 2026  
**Status:** Proposed navigation for the FELOH public platform; verify against the rendered release.

## Navigation principle

Navigation is a hierarchy of actions, not a row of equal destinations. The site serves two primary journeys: loc-care conversion and wider discovery. The persistent layer protects the first action; contextual links guide the second; the footer provides the complete directory.

## Persistent top bar

| Element | Destination | Purpose |
|---|---|---|
| FELOH identity / wordmark | `#home` | Return to the beginning and retain author identity |
| Direct call icon | `tel:+254719635415` | One-tap primary NAKEBUSEN contact |
| NAKEBUSEN route | `#nakebusen` | Open the loc-care service destination |

Keep this layer compact. Do not turn it into a full multi-item menu at narrow widths. The call icon must have an accessible name that clearly identifies NAKEBUSEN. The NAKEBUSEN route is distinct from the call action.

## Journey hierarchy

1. **Hero:** establish FELOH / GENJE ZA WARENA, explain the three practices in plain language, and offer a direct loc-care action plus a discovery action.
2. **Author and worldview:** explain who FELOH is and the ROOTED · SOVEREIGN · OPEN principles.
3. **Practices:** distinguish GRACE / NAKEBUSEN, GRIT / WARENA and GLORY / GENJE.
4. **Ideas and research:** present authored perspectives and a small number of evidence-linked research records with honest maturity labels.
5. **Project directory:** map repositories by role; do not imply that repository presence means release maturity.
6. **Supporting ecosystem:** explain FELOH Corpus, IKAI and Gallery without collapsing their authority boundaries.
7. **Participation:** provide audience-specific routes for clients, technologists, creatives, researchers, contributors and partners.
8. **NAKEBUSEN service destination:** publish service scope and fixed prices, then guide the customer through Discover → Enquire → Agree → Confirm.
9. **Closing invitation:** retain separate loc-care and research/project actions.
10. **Footer directory:** grouped discovery, practices, participation and contact routes.

## Navigation alternatives considered

| Pattern | Strength | Failure mode | Decision |
|---|---|---|---|
| Persistent bottom dock | Fast access to multiple destinations | Competes with mobile content, duplicates footer, creates a second persistent navigation system | Rejected |
| Full multi-item sticky mobile header | Familiar global navigation | Crowds identity and call action on narrow screens | Rejected |
| Compact identity + call + NAKEBUSEN route | Protects identity and highest-value commercial action | Must stay compact and accessible | Retained |
| Contextual in-page links | Keeps visitors oriented to their current task | Requires descriptive link text and valid targets | Retained |
| Grouped footer directory | Supports deeper exploration | Too late to be the only conversion route | Retained as complement |

## Contextual journeys

- **Client:** hero or top-bar NAKEBUSEN route → service fit and prices → call / WhatsApp enquiry → agree scope and price → human appointment confirmation.
- **Technologist:** WARENA practice → engineering records and repositories → specific collaboration enquiry.
- **Creative practitioner:** GENJE → sound, movement and creative practice → collaboration enquiry.
- **Researcher:** selected research record → specialist source → compare evidence or contact.
- **Contributor:** project directory → specialist repository → contribution instructions.
- **Institution / partner:** ecosystem context → direct email introduction.
- **Supporter:** share, contribute, introduce or ask about voluntary support; never reuse NAKEBUSEN service-payment details as a donation route.

Visitors do not need to identify themselves or understand the entire ecosystem before exploring.

## Footer structure

Group footer links by purpose:
- **Discover:** FELOH/worldview, ideas/research, project directory, ecosystem.
- **Practices:** NAKEBUSEN, WARENA, GENJE, Grace/Grit/Glory.
- **Participate:** collaboration, research, contribution and support routes.
- **Contact & visit:** NAKEBUSEN call, WhatsApp, Eldoret service location reference, FELOH email.

The footer is a directory, not a replacement for the top-bar call action or in-context service links.

## Constraints and release checks

- No persistent bottom dock.
- No full desktop navigation compressed into a crowded mobile header.
- No invented practice-specific phone numbers or separate business desks.
- No fake booking, checkout or automated payment confirmation.
- Keep the exact shop entrance and opening hours unverified until owner-confirmed.
- Verify all fragment IDs and external contact destinations.
- Test 320 CSS px reflow, zoom, keyboard access, focus visibility, screen-reader landmarks and target sizes in a real browser.
- The current copy is English-led; full Kiswahili content and human review remain outstanding.
- **ONLY NAKEBUSEN TRANSACTS.**
