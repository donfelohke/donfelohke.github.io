# FELOH flagship website preview

This directory contains a standalone redesign proposal. It is intentionally isolated from the existing root website so the current GitHub Pages site remains unchanged.

## Preview entry point

- `index.html` — homepage
- `ecosystem.html` — institutional overview
- `black-afrika.html` — FELOH Corpus / knowledge preservation
- `warena.html` — engineering and technology
- `genje.html` — creative expression
- `ikai.html` — research and experimentation
- `nakebusen.html` — commercial loc-care practice
- `about.html`, `work.html`, `research.html`, `contact.html`
- `assets/site.css`, `assets/site.js` — shared presentation and navigation

## Boundaries

- The root website and its existing URLs are not changed by this preview.
- Only NAKEBUSEN is a commercial transaction destination.
- Repository links use the canonical repository names.
- The design uses CSS and typography rather than images or external assets.
- Project descriptions are intentionally conservative; current status should be verified against source repositories before launch.

## Release gates before replacement

1. Complete and editorially review the Kiswahili translation. The unfinished language toggle has been removed so the interface does not falsely imply that translated content exists.
2. Verify all contact, map, WhatsApp and payment details with the owner.
3. Validate all repository and page links. A static relative-link check across the 11 HTML pages found no missing local targets. Five direct GitHub file links were fetched successfully, and canonical repository README records were confirmed for the six linked repositories.
4. Run HTML/CSS checks and test on current desktop and mobile browsers.
5. Test keyboard navigation, screen-reader labels, contrast, reduced motion and forced-colour modes.
6. Review copy, SEO metadata, sitemap, canonical URLs and structured data.
7. Obtain owner approval before moving the preview into the root website or changing GitHub Pages output.

## Refinements in this review pass

- Reworked the homepage around a clearer first-person proposition, source-backed selected work, the five institutional mandates and a distinct NAKEBUSEN commercial pathway.
- Rebuilt Work as a status-aware portfolio, including African knowledge programmes, the civilian aerospace programme, the WARENA MAVERIK auditor, IKAI research and GENJE creative-practice boundaries.
- Rebuilt Research as a programme atlas with temporal framing, research questions, current status and evidence discipline.
- Deepened the Black-Afrika, WARENA, GENJE and IKAI pages using their canonical repository mandates and documented boundaries.
- Clarified professional collaboration routes separately from NAKEBUSEN customer enquiries.
- Added page-specific canonical, Open Graph and description metadata across the preview.
- Added homepage social metadata and a canonical preview URL.
- Preserved explicit project-status caveats rather than implying prototypes or deployments exist.
- Expanded NAKEBUSEN payment guidance with the Till and merchant verification safeguards already published on the current live site.
- Improved mobile navigation close behaviour and Escape-key handling.
- Removed the non-functional language switch pending complete EN/SW parity.

These changes improve structure and content, but do not close browser, accessibility, bilingual, external-link, sitemap or owner-verification release gates. The preview canonical URLs intentionally point to the isolated `/preview/` path; they must be revised during any approved root-site migration.
