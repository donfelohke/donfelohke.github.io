# FELOH Sales, Copywriting & Industrial Design — Public Pathway Integration

**Date:** 30 December 2026  
**Status:** Public-platform integration specification · not yet rendered in the live website  
**Authority:** The website is a discovery and navigation surface. Specialist repositories remain authoritative for subject content and evidence.

---

## 1. Purpose

Extend the existing Work page subject pathway system with entry points for Sales & Commercial Development, Copywriting & Creative Communication, Industrial & Iconic Design, and Product & Market Research.

The public website must introduce a learner to a question, a first action and the correct specialist source. It must not duplicate full curricula, become an LMS or imply accreditation.

## 2. Public pathway cards

| Public pathway | Specialist source of truth | Public promise |
|---|---|---|
| Sales & Commercial Development | NAKEBUSEN docs/learning/SALES-AND-COMMERCIAL-DEVELOPMENT-PRACTICUM-2026-12-30.md | Learn prospecting, cold calling, discovery, offers, objections, follow-up and retention. |
| Copywriting & Creative Communication | GENJE docs/learning/COPYWRITING-AND-CREATIVE-COMMUNICATION-PRACTICUM-2026-12-30.md | Practise Brandcopy, Salescopy, Designcopy, Adcopy, Webcopy and Techcopy. |
| Japanese Industrial & Iconic Design | WARENA docs/case-studies/JAPANESE-INDUSTRIAL-AND-ICONIC-DESIGN-CASE-STUDIES-2026-12-30.md | Study Toyota, Kikkoman, Sony Walkman and Naoto Fukasawa through source-linked cases. |
| Product & Market Research | IKAI docs/learning/PRODUCT-AND-MARKET-RESEARCH-METHODS-PRACTICUM-2026-12-30.md | Learn observation, object analysis, interviews, usability and market-evidence methods. |

These target paths are canonical main-branch destinations once the corresponding specialist PRs merge. Until then, do not publish links to working branches as permanent learning resources.

## 3. Page placement and conversion boundaries

- Add the pathways to work.html#pathways, after the existing research and movement examples.
- Preserve the existing five-repository identity map and current page design system.
- Keep the homepage and NAKEBUSEN service journey conversion-first.
- **ONLY NAKEBUSEN TRANSACTS commercially.**
- Sales learning is educational content, not a new sales channel, booking workflow or payment route.
- Do not add customer-data capture, course registration, progress tracking, analytics or external scripts.
- Use text-first editorial cards; no images are required.
- Keep all pathway claims labelled as working, self-paced materials until exercises and review evidence exist.

## 4. Required content per card

Each card should show:
- programme name and specialist owner;
- one concrete learning question;
- a small first exercise;
- the current maturity label;
- a direct link to the specialist source record;
- an explicit statement where the pathway is a working design rather than a completed course.

## 5. Acceptance criteria

- [ ] Specialist PRs are merged and main-branch target links resolve.
- [ ] Work page cards link to the canonical specialist paths, not branch URLs.
- [ ] Existing homepage conversion, service prices, contact routes and payment safeguards remain unchanged.
- [ ] No new commercial transaction or booking path is introduced.
- [ ] Static HTML/CSS, mobile-first and image-free constraints remain intact.
- [ ] Sitemap, local-link tests and Pages artifact include any changed route (no new route is required for this addition).
- [ ] HTML/link tests pass.
- [ ] Human review confirms copy accuracy, page hierarchy, keyboard navigation and mobile layout.

## 6. Sequencing

The Work page currently has other open pull requests that also modify work.html. Integrate this tranche after those changes are reconciled to avoid conflicting edits and duplicate page structures. This specification does not claim that the public page has already been changed or deployed.
