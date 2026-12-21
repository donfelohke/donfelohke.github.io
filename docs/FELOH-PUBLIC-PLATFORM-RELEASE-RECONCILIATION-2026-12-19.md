# FELOH Public Platform — Release Reconciliation

**Date:** 19 December 2026  
**Repository:** `donfelohke/donfelohke.github.io`  
**Default branch:** `main`  
**Merged PR:** [#264 — Research-led FELOH homepage](https://github.com/donfelohke/donfelohke.github.io/pull/264)  
**Merge commit:** `cfdc517a40afb31a28e9f36da07d140f000193c2`

## Confirmed repository state

- PR #264 merged successfully on 19 December 2026.
- Merge commit: `cfdc517a40afb31a28e9f36da07d140f000193c2`.
- Main-branch `index.html` blob: `d8ef0a5b4c0cdbe17d8636f9aeb0a196f87fbe81`.
- Main source contains the revised hero, service-fit guide and four selected research cards.
- Main source now includes owner-confirmed manual M-PESA payment instructions: Buy Goods Till **3511456**, merchant **FELIX LWOVA**.
- Main README, comparison and navigation specification are present with the revised content.
- Repository merge is confirmed. GitHub Pages deployment is not confirmed by this record.

## What was reconciled

1. **Commercial truth:** the old README contained a Till number and merchant name. These were removed from the proposed and merged public README because the newer page withheld them pending owner verification. The owner has now explicitly confirmed the current Till and merchant instructions; they are restored consistently in the public page and README.
2. **Navigation truth:** the specification now matches the compact FELOH identity / direct call / NAKEBUSEN top bar, contextual in-page links and grouped footer. No persistent bottom dock or crowded full mobile menu is used.
3. **Customer journey:** the correct sequence is Discover → Enquire → Agree → Confirm. Payment is not appointment confirmation.
4. **Research maturity:** selected research cards link to specialist sources and state what has not been implemented, tested or qualified.
5. **Source authority:** FELOH is the author and connecting identity; GRACE = NAKEBUSEN; GRIT = WARENA; GLORY = GENJE. FELOH Corpus governs shared identity and cross-project relationships; specialist repositories own their respective work. **ONLY NAKEBUSEN TRANSACTS.**

## Current public facts retained

- NAKEBUSEN is the sole current loc-care operating practice and only commercial transaction interface.
- Eldoret is the sole current operating base; Lodwar/Kanamkemer is provenance, not another branch.
- Published prices: Retouch & Styling KES 700; Sisterlocs Retie KES 1,500; Artificial Locs Installation KES 3,500 (mid-back, materials included).
- Call / WhatsApp: +254 719 635 415; email: mela9ine@proton.me.
- An enquiry is not a booking. A person confirms suitability, scope, availability, timing and price.
- Exact shop entrance and operating hours are not verified. Do not add unsupported map pins, hours, testimonials, review scores or booking schema.
- Manual M-PESA payment: Lipa na M-PESA → Buy Goods and Services → Till **3511456**; verify merchant **FELIX LWOVA** and exact agreed amount before authorising. Owner confirmed these details on 19 December 2026.

## Design decision

Retain the two-speed editorial service architecture. The top bar protects identity and the highest-value customer action; the body carries audience-specific next steps; the footer acts as the deeper directory. A persistent bottom dock duplicates the footer and competes for mobile viewport space. A full desktop-style header crowds the call action and identity on narrow screens.

## Standards research

- WCAG 2.2 reflow: ordinary vertical content must remain usable without two-dimensional scrolling at 320 CSS px; test the 400% zoom equivalent. [W3C](https://www.w3.org/WAI/WCAG22/Understanding/reflow)
- WCAG 2.2 target size: 24 × 24 CSS px minimum subject to defined exceptions; 44px is a stronger design target, not a universal WCAG minimum. [W3C](https://www.w3.org/WAI/WCAG22/Understanding/target-size-minimum)
- WCAG language: set the page language correctly and mark passages in other languages where required. A Kiswahili switch requires reviewed Kiswahili copy, not just UI chrome. [W3C](https://www.w3.org/WAI/WCAG22/Understanding/language-of-page)
- Search presentation: use concise descriptive title text aligned with visible page purpose. [Google Search Central](https://developers.google.com/search/docs/appearance/title-link)
- Privacy: ODPC MSME guidance calls for understanding personal data, purpose, storage, access and retention; external messaging services have their own processing terms. [ODPC 2025 guidance](https://www.odpc.go.ke/wp-content/uploads/2025/11/ODPC-%E2%80%93-Guidance-Note-on-Processing-by-MSMEs.pdf)

## Release gates not yet demonstrated

- Human-reviewed full Kiswahili edition.
- Real mobile and desktop screenshots.
- 320 CSS px reflow and 200% / 400% zoom.
- Keyboard-only and screen-reader task completion.
- Rendered contrast / focus / hover checks across all context surfaces.
- Live call, WhatsApp and email destination verification.
- Real work evidence with explicit publication consent.
- The Till and merchant values are owner-confirmed; continue to verify the recipient and amount on the payer's M-PESA screen before authorising.
- User testing with both a loc-care customer and a discovery-oriented visitor.
- Successful GitHub Pages deployment for the merged commit.

Source tests and static validation are not substitutes for these human and browser checks. No WCAG conformance, conversion improvement or production deployment is claimed by this document.

## Current status

**Merged to main.** The page source is updated. **Live deployment is behind main.** A fresh public-site fetch after merge still returned the previous homepage.


## Observed public deployment state — 19 December 2026

A live fetch of [https://donfelohke.github.io/](https://donfelohke.github.io/) after the merge still returned the previous published homepage, not the merged source. The live response still showed the older multi-item navigation, the older hero copy, the customer-journey label “Care”, and the previous M-PESA Buy Goods Till / merchant instructions. This means the repository is updated but the public deployment has not yet caught up.

**Operational note:** the currently served page and the updated source now agree on the owner-confirmed Till and merchant values. The rest of the page remains behind the merged source until deployment catches up.


## Superseding correction — 21 December 2026

The payment separation described in this historical release record has since been clarified by the owner. The merchant, Till and instructions are confirmed for **Independent Works — Payments & Support**, not as the NAKEBUSEN service-payment route. The confirmed details are M-PESA → Lipa na M-PESA → Buy Goods and Services → Till **3511456**, merchant display name **FELIX LWOVA**. The public homepage and current governance now publish this as voluntary independent-works support, separate from NAKEBUSEN service transactions. See [the current support policy](INDEPENDENT-WORKS-PAYMENTS-AND-SUPPORT-2026-12-21.md). Historical statements above describe the earlier release state and are superseded where they conflict with this correction.
