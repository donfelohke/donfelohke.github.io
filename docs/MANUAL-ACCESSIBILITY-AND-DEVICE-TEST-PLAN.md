# Manual Accessibility & Real-Device Acceptance Plan

**Status:** Prepared; manual execution not yet evidenced.  
**Scope:** All 13 routes in `preview/`, with deeper task testing on Home, NAKEBUSEN Services and Visit.

Automated Chromium and axe-core checks are useful regression gates. They do not prove that TalkBack, NVDA, touch targets, zoom, keyboard workflows or physical-device rendering work correctly for real people.

## 1. Test matrix

| Platform | Browser | Assistive technology | Required coverage |
|---|---|---|---|
| Android phone (real device) | Chrome | TalkBack | All 13 routes; header, primary navigation, quick dock, links, page landmarks, heading sequence, call/WhatsApp/map actions |
| Windows 11 (real device) | Firefox | NVDA | All 13 routes; browse mode, landmarks, headings, links, active navigation, focus order, announcements |
| Windows 11 (real device) | Chrome or Edge | NVDA | Home, Services, Visit; compare announcements and keyboard interaction |
| Android phone (real device) | Chrome | No AT / touch | 320–430 CSS px, portrait/landscape, browser zoom/text scaling, dock safe area, horizontal overflow, tap targets |
| Desktop/laptop | Firefox and Chromium | Keyboard only | Tab/Shift+Tab, visible focus, skip link, navigation, all actions, 200% zoom and reflow |

Record actual model, OS build, browser version and assistive-technology version. Do not record a test as complete without these details.

## 2. TalkBack procedure

1. Enable TalkBack and open the preview on a real Android device.
2. Start at the top of each route. Confirm the page title and language are announced appropriately.
3. Navigate by headings. Confirm one H1, logical H2/H3 order and no skipped or repeated heading structure.
4. Navigate by landmarks. Confirm banner/header, primary navigation, main, content information/footer and quick navigation are understandable and distinguishable.
5. Swipe through the header. Confirm the brand link, Call action, language review status, Powered by WARENA attribution and FELOH identity are not merged into an unintelligible announcement.
6. Explore the horizontally scrollable primary navigation. Confirm users can discover every route, understand that the row scrolls, and identify the current route.
7. Explore the fixed quick dock. Confirm it does not obscure the final content or focus target and all actions have clear names.
8. On Home, locate both portfolio and NAKEBUSEN pathways. Confirm all three published prices are announced with their service names.
9. On Services, navigate through each service, price, enquiry link, booking sequence and payment safeguard. Confirm no payment instruction can be confused with appointment confirmation.
10. On Visit, test the directions link, phone link and WhatsApp link. Confirm external destinations are announced as links and their purpose is clear.
11. Return to the top and use the skip link. Confirm it moves focus to the main content.
12. Record every unexpected announcement, focus loss, unlabeled control, confusing order or obstructed element.

## 3. NVDA procedure

1. Use a real Windows device with NVDA and Firefox. Repeat the core test in Chrome or Edge.
2. Use NVDA browse mode and heading navigation. Confirm the single H1 and meaningful section headings.
3. Use landmark navigation. Confirm the header, navigation, main content and footer can be found quickly.
4. Use link lists. Confirm repeated links are distinguishable by purpose and context.
5. Use Tab and Shift+Tab. Confirm logical focus order and visible focus on every interactive element.
6. Confirm the active navigation state is conveyed accessibly, not only by colour.
7. Test horizontal navigation with keyboard and screen-reader commands; confirm the scrollable row is discoverable and does not trap focus.
8. Test the fixed dock at normal and 200% zoom. Confirm it does not cover controls or content.
9. On Services, verify the service/price association, WhatsApp links, appointment steps and payment warnings.
10. Record browser/AT versions, route, exact reproduction steps and observed output for every defect.

## 4. Physical-device and responsive checks

Test at a minimum:
- 320 CSS px, 360 CSS px, 390 CSS px and 430 CSS px viewport widths.
- Portrait and landscape on an Android phone.
- 200% browser zoom and enlarged system text.
- Keyboard-only operation on desktop.
- Touch target size and spacing for all interactive elements; aim for at least 44 × 44 CSS px where practical.
- No page-level horizontal overflow.
- Header zones do not collide or clip; primary navigation remains horizontally scrollable.
- Bottom dock respects safe-area insets and never obscures the last actionable content.
- Long service names, prices, email addresses and external URLs wrap without clipping.
- Browser back/forward and direct route loading work for all 13 paths.
- Reduced-motion preference is respected.

## 5. Route checklist

- [ ] Home
- [ ] Ecosystem
- [ ] Practices (legacy route)
- [ ] About
- [ ] Work
- [ ] Research
- [ ] Contact
- [ ] Black-Afrika
- [ ] WARENA
- [ ] GENJE
- [ ] IKAI
- [ ] NAKEBUSEN Services
- [ ] Visit NAKEBUSEN

## 6. Evidence record template

For each test run, record:

| Field | Value |
|---|---|
| Tester | [name / role] |
| Date and time | [local date/time] |
| Physical device | [manufacturer / model] |
| OS and build | [version] |
| Browser and version | [version] |
| Assistive technology and version | [TalkBack / NVDA version or N/A] |
| Route(s) | [exact URLs] |
| Viewport / orientation | [CSS px; portrait/landscape] |
| Test steps | [numbered reproduction] |
| Result | [PASS / FAIL / BLOCKED] |
| Defect / severity | [description / severity] |
| Evidence | [screenshot, recording, issue or test note] |
| Retest | [date, version, result] |

## 7. Exit criteria

A manual gate passes only when:
- Every route has been traversed with the selected assistive technology.
- No critical or serious blocker remains in navigation, reading order, focus, customer actions or appointment/payment comprehension.
- Any moderate defects have an owner, issue and accepted remediation plan.
- The Home, Services and Visit customer journey is understandable without sight.
- Physical-device checks show no clipped header, inaccessible navigation, obstructed dock or broken primary action.
- Evidence records are committed or linked from the release PR.

**Current state:** Not run on physical Android/Windows devices in this workflow. Do not mark TalkBack, NVDA or real-device testing as passed based only on automated CI.
