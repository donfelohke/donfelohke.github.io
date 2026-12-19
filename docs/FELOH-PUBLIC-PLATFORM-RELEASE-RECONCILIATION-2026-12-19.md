# FELOH Public Platform — Release Reconciliation

**Date:** 19 December 2026  
**Repository:** `donfelohke/donfelohke.github.io`  
**Default branch at review:** `main`  
**Integration candidate:** [PR #264](https://github.com/donfelohke/donfelohke.github.io/pull/264)

## Repository state at review start

- `main`: `d798ece5fd74c18e751a5868ebd77ac8d14ab527`.
- PR #264: `content/authoritative-audience-architecture-2026-12-19` at `c48630ee51b965e3187e2892f7e0c9cf0932e5a9`.
- Comparison: 33 commits ahead, 0 behind; GitHub reported the PR as open and mergeable.
- The live site remains the revision deployed from `main` until an authorised merge and successful Pages deployment.

## Reconciliation findings

1. **The page and README must tell the same commercial truth.** The older main README contained an M-PESA Till and merchant name. The proposed public page intentionally withheld those identifiers pending current owner verification. The proposed README now removes the stale identifiers and explicitly prohibits inferring payment instructions from old documents.
2. **The navigation specification must match the page.** The actual design uses a compact FELOH identity / call / NAKEBUSEN top bar, contextual in-page links and a grouped footer. It does not use a full multi-item persistent header or bottom dock.
3. **The customer journey must use the correct sequence:** Discover → Enquire → Agree → Confirm. Payment is not appointment confirmation.
4. **Research maturity must remain bounded.** Selected research cards link to specialist sources and state what has not been implemented, tested or qualified.
5. **Main must be updated through the integration PR.** Do not bypass the repository's branch and review workflow with unrelated direct commits.

## Current public facts retained

- NAKEBUSEN is the sole current loc-care operating practice and only commercial transaction interface.
- Eldoret is the sole current operating base; Lodwar/Kanamkemer is provenance, not another branch.
- Published prices: Retouch & Styling KES 700; Sisterlocs Retie KES 1,500; Artificial Locs Installation KES 3,500 (mid-back, materials included).
- Call / WhatsApp: +254 719 635 415; email: mela9ine@proton.me.
- An enquiry is not a booking. A person confirms suitability, scope, availability, timing and price.
- Exact shop entrance and operating hours are not verified. No unsupported map pin, hours, testimonial, review score or booking schema should be added.
- Public payment identifiers remain omitted until the owner verifies the exact current instructions.

## Design decision

Retain the two-speed editorial service architecture. The top bar protects identity and the highest-value customer action; the body carries audience-specific next steps; the footer acts as the deeper directory. Reject a persistent bottom dock because it duplicates the footer and competes for mobile viewport space. Reject a full desktop-style header on narrow screens because it crowds the call action and brand identity.

## Standards research

- WCAG 2.2 reflow: ordinary vertical content must remain usable without two-dimensional scrolling at 320 CSS px; test the 400% zoom equivalent. [W3C](https://www.w3.org/WAI/WCAG22/Understanding/reflow)
- WCAG 2.2 target size: 24 × 24 CSS px minimum subject to defined exceptions; 44px is a stronger design target, not a universal WCAG minimum. [W3C](https://www.w3.org/WAI/WCAG22/Understanding/target-size-minimum)
- WCAG language: set the page language correctly and mark passages in other languages when required. A Kiswahili switch requires reviewed Kiswahili copy, not just UI chrome. [W3C](https://www.w3.org/WAI/WCAG22/Understanding/language-of-page)
- Search presentation: use concise descriptive title text aligned with visible page purpose. [Google Search Central](https://developers.google.com/search/docs/appearance/title-link)
- Privacy: ODPC MSME guidance calls for an understanding of personal data, purpose, storage, access and retention; external messaging services have their own processing terms. [ODPC 2025 guidance](https://www.odpc.go.ke/wp-content/uploads/2025/11/ODPC-%E2%80%93-Guidance-Note-on-Processing-by-MSMEs.pdf)

## Release gates not yet demonstrated

- Human-reviewed full Kiswahili edition.
- Real mobile and desktop screenshots.
- 320 CSS px reflow and 200% / 400% zoom.
- Keyboard-only and screen-reader task completion.
- Rendered contrast / focus / hover checks across all context surfaces.
- Live call, WhatsApp and email destination verification.
- Real work evidence with explicit publication consent.
- Owner verification of any future public payment instruction.
- User testing with both a loc-care customer and a discovery-oriented visitor.

Source tests and static validation are not substitutes for these human and browser checks. No WCAG conformance, conversion improvement or production deployment is claimed by this document.

## Authority and change control

FELOH is the author and connecting identity. GRACE = NAKEBUSEN; GRIT = WARENA; GLORY = GENJE. FELOH Corpus governs shared identity and cross-project relationships; specialist repositories own their respective work. **ONLY NAKEBUSEN TRANSACTS.**

This record is part of the proposed PR #264 integration. Merge and deployment status must be reported from the actual GitHub result, never inferred from a successful file update.
