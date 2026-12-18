# NAKEBUSEN Public Page Revamp & QA Record

**Updated:** 16 December 2026  
**Scope:** Public homepage, mobile navigation, language controls, bilingual service-policy copy and release gates.  
**Status:** SOURCE UPDATED · PR VALIDATION PASSED · PAGES DEPLOYMENT RECORDED · HUMAN / LIVE VISUAL QA PENDING.

## 1. Design and customer journey

The current page remains a static, bilingual, text-first publication. This update preserves the approved visual system and service boundaries while making the mobile journey easier to navigate.

- Keep NAKEBUSEN and its complete promise, **Beautiful Roots. Considered Loc Care.**, ahead of founder and ecosystem context.
- Keep the four mobile quick-navigation destinations: Services, Process, Visit and Enquire.
- Keep the three fixed-price loc-care services and their approved scope.
- Keep The Black Pearl as an editorial signature, not a separate offer, service, booking route or beauty standard.
- Do not introduce unapproved client imagery, remote fonts, tracking, third-party runtime, a booking engine, checkout or payment form.

## 2. Bilingual service-policy correction

The FAQ and Visit content state that home visits are not an approved public service or standard offer. Any off-site request is an enquiry only; a specific arrangement requires explicit operator approval and direct confirmation of location, suitability, practitioner readiness, availability and any travel terms.

The English and Kiswahili content must remain aligned. This wording does not create a new service or change the public service catalogue.

## 3. Navigation and responsive behaviour

The primary navigation remains descriptive. The mobile dock provides four direct destinations:

1. Services — `#services`
2. Process — `#process`
3. Visit — `#visit`
4. Enquire — `#enquire`

The four-column dock is sized for narrow screens, with dedicated 360px and below adjustments. The language switch retains native radio controls and visible keyboard focus; its labels use 44px-class targets.

## 4. Accessibility and performance references

Use **WCAG 2.2** as the normative accessibility reference, including:
- keyboard operation and visible focus;
- target size and adequate separation;
- reflow at 320 CSS pixels;
- language identification for passages in another language;
- contrast for text and essential interface states.

Reference: W3C, *Web Content Accessibility Guidelines (WCAG) 2.2*, https://www.w3.org/TR/WCAG22/

Where field data is available, evaluate Core Web Vitals at the 75th percentile and segment mobile and desktop:
- Largest Contentful Paint (LCP): ≤ 2.5 seconds;
- Interaction to Next Paint (INP): ≤ 200 milliseconds;
- Cumulative Layout Shift (CLS): ≤ 0.1.

No field measurements or Lighthouse/PageSpeed results are claimed in this source review.

Reference: Google Search Central, *Understanding Core Web Vitals and Google search results*, https://developers.google.com/search/docs/appearance/core-web-vitals

## 5. Automated validation and workflow governance

The website currently retains its existing pull-request validation workflows. The website PR validation passed, and the merged main revision was subsequently deployed by GitHub Pages workflow run [#49669416158](https://github.com/donfelohke/donfelohke.github.io/actions/runs/49669416158). This confirms the workflow reported a successful deployment; it does not establish that every viewport, language state or assistive-technology path has been visually inspected.

A separate proposal in PR #253 sought to remove overlapping validation workflows and consolidate checks into the Pages workflow. That workflow change has **not** been carried into this branch. Keep workflow consolidation as a separately reviewed change; do not remove a workflow or alter deployment triggers as part of a visual/navigation reconciliation.

Automated source tests do not establish browser, device, screen-reader, field-performance or live-deployment verification.

## 6. Outstanding release gates

The following remain **PENDING** until evidenced:
- human Kiswahili editorial review;
- real-device mobile review, including 320 CSS-pixel reflow and text zoom;
- keyboard-only and screen-reader review;
- manual contrast and focus inspection in rendered browsers;
- mobile dock usability at 320px and 360px;
- WhatsApp, telephone, email and map handoff checks;
- Pages build/deployment result for the merged commit: workflow run #49669416158 succeeded;
- live URL visual and interaction inspection after deployment;
- field performance data, if available.

A source diff, successful unit test, merge or Pages workflow dispatch is not proof of live publication or accessibility conformance.


## 7. 18 December 2026 — Black Pearl homepage overhaul

The approved homepage refinement has been merged to `main` in PR #257. Merge commit: `0fadd27bcb82f3072e8b67f798cef1175a8ada93`.

### Editorial and commercial presentation
- Strengthened the opening hierarchy around **THE BLACK PEARL · NAKEBUSEN LOC CARE · ELDORET, KENYA**, while retaining the canonical H1 **Beautiful roots.** and the supporting proposition **Considered loc care, rooted in skill, individuality and respect.**
- Reworked the hero copy to explain the three specialist services, clear prices, agreed scope and direct human confirmation.
- Refined the service-price panel and visual hierarchy with a restrained charcoal, forest, ivory and ochre editorial treatment.
- Expanded the Black Pearl explanation to explicitly position it as NAKEBUSEN's editorial signature, rooted in Black excellence, self-definition, dignity and considered craft.
- Added the five operating values: Dignity, Craft, Clarity, Consistency and Integrity.
- Clarified the origin: NAKEBUSEN began in Kanamkemer, Lodwar; Eldoret is the sole current operating base.

### Language and implementation
- Added a small first-party language controller only: browser-language preference on first visit, English fallback, manual EN/SW switching and locally persisted preference.
- No analytics, remote fonts, third-party scripts, external runtime, stock/AI imagery, booking engine or payment integration added.
- Preserved the native static HTML/CSS architecture and existing mobile navigation.
- Removed duplicate Python test method definitions so every declared regression test executes.

### Commercial and safety boundaries preserved
- Retouch & Styling — KES 700.
- Sisterlocs Retie — KES 1,500.
- Artificial Locs Installation — KES 3,500; finished mid-back length and required installation materials included.
- No invented wash, treatment, repair or other service inclusions.
- No unverified M-PESA till, paybill or merchant identifier.
- No invented opening hours, exact shop entrance, live availability or booking confirmation.
- Lodwar remains provenance, not a second branch; home visits remain unpublished and unapproved as a standard service.

### Validation status
- Pull-request regression tests passed (20 tests) on commit `722e0cd1e9e29eb07711ef49902dc6fab52a75e2` in run #50373061383.
- Static site validation passed on the same revision in run #50373061412.
- GitHub Pages pull-request workflow completed successfully in run #50373061261.
- Main-branch site checks passed in run #50373215799.
- Main-branch static validation passed in run #50373215848.
- GitHub Pages build and deployment passed in run #50373215782 for commit `98cb01e9493ed7f51c69445bb123ec96bbee49c3`.
- The published homepage was fetched after deployment. Its title, revised editorial hero, three service prices, Black Pearl section, Lodwar origin, contact links and footer were present. This verifies published text/content, not rendered visual appearance.
- Human visual browser review, real-device checks, Kiswahili editorial review and live deployment verification remain pending. Passing source tests alone does not establish those outcomes.
