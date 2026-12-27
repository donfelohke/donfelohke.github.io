# Website Release Checklist

**Updated:** 27 December 2026  
A specification or passing source test is not proof of deployment. This checklist follows the repository's GitHub Pages workflow.

## Source validation

- [ ] Pull-request validation workflows pass the dependency-free Python regression suite.
- [ ] One public HTML document; no JavaScript files, scripts or Node dependencies.
- [ ] Internal anchors and local assets resolve; no duplicate IDs or stale fragment links.
- [ ] Primary identity: NAKEBUSEN · LOCS · ELDORET, KENYA.
- [ ] Commercial promise: Beautiful Roots. Considered Loc Care.
- [ ] WARENA attribution: NAKEBUSEN · WARENA POWERED.
- [ ] Navigation follows SERVICES → PROCESS → M-PESA → VISIT → ENQUIRE.
- [ ] Mobile quick-navigation dock exposes all five destinations: Services, Process, M-PESA, Visit and Enquire.
- [ ] Page order follows hero → services → approach → four-stage customer journey → FAQ → M-PESA → visit → enquiry → founder/GENJE context.
- [ ] Exactly three public service cards with fixed prices: KES 700, KES 1,500 and KES 3,500.
- [ ] Artificial Locs Installation is described as mid-back length with required materials included.
- [ ] No unconfirmed wash, detox, repair, extra length/count, method or completion-time claim.
- [ ] NAKEBUSEN is not described as offering braiding; nail care is not a public service card or published price.
- [ ] No public DIGITAL service section or IKAI mention.
- [ ] THE BLACK PEARL is presented only as a NAKEBUSEN editorial signature, not a separate offer or unsupported luxury claim.
- [ ] Lodwar is stated as provenance; Eldoret remains the sole current operating base.
- [ ] Public prices, location and contacts match the facts register and enterprise source catalogue.
- [ ] Location link uses the owner-supplied Google Maps pin and identifies F743+R35 · Malel · Eldoret–Kapsabet / Kisumu Road (C39); exact entrance remains unverified.
- [ ] Local names (King's Square Apartments, OLVHT House, Rift Valley Feed & Care, Stendi Kisa, Kapseret Centre) are used only as orientation references, not invented exact entrance directions.
- [ ] Nearby business directory distinguishes verified map listings from owner-supplied, unverified walking radii; no unsupported exact-distance or opening-hour claims.
- [ ] Transport copy distinguishes Main Stage / Trocadero / Langas / Corner Mbaya from confirmed Malel drop-off arrangements; customers are told to confirm the route with the conductor.
- [ ] Home-visit wording is enquiry-only and conditional; no guaranteed coverage, availability or standard service is implied.
- [ ] Published M-PESA merchant name FELIX LWOVA and Till number 3511456; no customer-facing “Buy Goods” wording; matches PF-045.
- [ ] Payment instructions require service/amount agreement, merchant/amount verification, PIN privacy and retained confirmation.
- [ ] Payment does not create or confirm an appointment; no automated checkout, STK push or payment-success claim.
- [ ] No independent-work donation, contribution, payment rail, merchant identifier or payment instruction is present.
- [ ] Enquiry is not represented as a booking.
- [ ] English/Kiswahili content parity and en_KE / sw_KE social metadata match implementation.
- [ ] Documentation and sitemap match implementation.
- [ ] Review the complete diff for accidental changes to customer-facing claims or language parity.

## Manual review

- [ ] 320–1440 CSS-pixel responsive review.
- [ ] Keyboard-only operation and visible focus.
- [ ] Screen-reader landmarks and heading hierarchy.
- [ ] Contrast, 320px reflow, text-spacing overrides and reduced-motion/transparency review.
- [ ] Verify mobile dock labels, touch targets and spacing at 320px and 360px widths.
- [ ] WhatsApp, telephone, email and map handoff.
- [ ] Human Kiswahili review.
- [ ] Confirm no unapproved checkout, booking, analytics, tracking or third-party runtime.

## GitHub Pages publication model

- Pull-request workflows validate proposed source; they do not publish the site.
- A push to `main` triggers the Pages workflow, which builds and deploys the site when its jobs succeed.
- A green validation workflow is not proof that the Pages deployment job completed. Inspect the actual Pages workflow run and deployment result.

## Release evidence

- [ ] Review complete diff and required CI results.
- [ ] Merge to `main` under repository contribution rules.
- [ ] Confirm Pages workflow triggered for the resulting `main` commit.
- [ ] Confirm build and deployment jobs succeeded; record workflow run URL and deployed commit SHA.
- [ ] Inspect the live homepage and key service, contact, location and payment-safety content.
- [ ] Record post-deployment smoke-test evidence, including representative mobile and desktop checks.

Do not claim a release until the deployment job and live inspection are evidenced.
