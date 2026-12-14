# NAKEBUSEN Public Page Revamp & QA Record

**Date:** 14 December 2026  
**Scope:** Public homepage, mobile navigation, language controls, bilingual service-policy copy and release gates.  
**Status:** SOURCE CHANGE READY FOR REVIEW · AUTOMATED PR CHECKS PASS · LIVE QA NOT YET PERFORMED.

## 1. Design intent

Preserve the current NAKEBUSEN visual identity and static publication model while making the first screen more deliberate and the mobile customer journey easier to navigate.

- Retain charcoal/black, forest green, warm ivory, clay and muted ochre.
- Keep the customer promise and three fixed-price services ahead of founder and ecosystem context.
- Reduce oversized desktop hero typography and excess vertical space without weakening the editorial character.
- Keep the mobile quick-navigation dock task-oriented and include the Visit/contact destination.
- Keep service scope, prices and enquiry/booking boundaries explicit.
- Do not introduce unapproved photography, generated client imagery, remote fonts, tracking, third-party runtime or JavaScript.

## 2. Content correction

The Kiswahili FAQ and Visit section previously implied that home visits could be arranged. That contradicted the approved service catalogue and the English copy.

The revised Kiswahili copy now states that:
- home visits are not an approved public service or standard offer;
- an off-site request is an enquiry only;
- any exceptional arrangement requires explicit operator approval and direct confirmation.

This correction does not create a new service or change the public service catalogue.

## 3. Accessibility and interaction references

The implementation review uses **WCAG 2.2** as the normative reference, including:
- keyboard operation and visible focus;
- minimum target size and adequate separation;
- reflow at 320 CSS pixels;
- language identification for passages in another language;
- contrast for text and essential interface states.

The language switch retains native radio controls and visible focus styling; its labels are increased to 44px-class targets. The mobile dock exposes four direct anchor destinations: Services, Process, Visit and Enquire.

Reference: W3C, *Web Content Accessibility Guidelines (WCAG) 2.2*, https://www.w3.org/TR/WCAG22/

## 4. Performance targets

Where field data is available, evaluate Core Web Vitals at the 75th percentile and segment mobile and desktop:
- Largest Contentful Paint (LCP): ≤ 2.5 seconds;
- Interaction to Next Paint (INP): ≤ 200 milliseconds;
- Cumulative Layout Shift (CLS): ≤ 0.1.

No field measurements or Lighthouse/PageSpeed results are claimed in this source review.

Reference: Google Search Central, *Understanding Core Web Vitals and Google search results*, https://developers.google.com/search/docs/appearance/core-web-vitals

## 5. CI workflow consolidation

The website previously ran the same dependency-free Python regression command in three workflows. The two overlapping standalone validation workflows are removed; the GitHub Pages workflow remains the single authoritative path for pull-request validation and main-branch publication. Its validation job still runs on pull requests; deployment remains gated to pushes on the default branch. The Python runtime is standardized to 3.12, and `actions/setup-python` is pinned to the verified v7.1.0 commit SHA.

This reduces duplicated checks without changing the static publication model. The active `protect-main` ruleset was inspected: it contains deletion and non-fast-forward protections only, with no required status-check names that would be orphaned by this consolidation. Legacy branch-protection reads remain unavailable to the integration.

## 6. Automated regression coverage

The source test suite adds assertions for:
- parity of the English and Kiswahili home-visit policy;
- absence of the superseded Kiswahili home-visit availability statements;
- all four mobile quick-navigation destinations;
- keyboard-focus selectors and 44px-class language control sizing.

The consolidated GitHub Pages validation job passed on 14 December 2026 for commit `6dcc53d38389db4ef741e527c258109c31c7a9b6`. This is automated source regression validation only; it is not browser, device, screen-reader or deployment verification.

## 7. Outstanding release gates

The following remain **PENDING** until evidenced:
- human Kiswahili editorial review;
- real-device mobile review, including 320 CSS-pixel reflow and text zoom;
- keyboard-only and screen-reader review;
- manual contrast and focus inspection in rendered browsers;
- WhatsApp, telephone, email and shared-map handoff checks;
- Pages build/deployment result for the merged commit;
- live URL inspection after deployment;
- field performance data, if available.

A source diff, successful unit test, merge or Pages workflow dispatch is not proof of live publication or accessibility conformance.
