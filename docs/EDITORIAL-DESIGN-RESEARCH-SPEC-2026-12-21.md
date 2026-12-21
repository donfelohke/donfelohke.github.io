# F3L0H / NAKEBUSEN — Editorial Design Research Specification

**Date:** 21 December 2026  
**Status:** DESIGN SPECIFICATION · not yet an implementation claim  
**Public surface:** https://donfelohke.github.io/  
**Source baseline:** `main` · `index.html` (single-file static HTML/CSS)  
**Related:** [WEB-DESIGN-STANDARDS.md](./WEB-DESIGN-STANDARDS.md) · [ARCHITECTURE.md](./ARCHITECTURE.md) · [FELOH-HOMEPAGE-COMPLETION-2026-12-19.md](./FELOH-HOMEPAGE-COMPLETION-2026-12-19.md)

## Research problem

How to make the existing F3L0H / NAKEBUSEN identity more **original, polished and memorable** without replacing its ideas with a generic 2026 website template.

**Governing answer:** distinctive editorial design, not trend accumulation. The differentiators are the authored language, brand relationships, loc care + engineering + creative practice combination, and inspectable sources. Develop a visual grammar around those assets.

---

## 1. Adopt / adapt / reject

| Design approach | Decision | Application |
|-----------------|----------|-------------|
| Editorial typography | **Adopt** | Brand phrases carry visual hierarchy |
| Controlled asymmetry | **Adopt** | Hero and selected-work rhythm |
| Tactile detail | **Adapt** | Restrained texture; authentic work imagery |
| Bento grids | **Adapt** | Only where they clarify discipline / maturity |
| Kinetic typography | **Adapt** | One restrained signature, not constant motion |
| Scrollytelling | **Limit** | Ordinary scrolling; no scroll hijacking |
| Glassmorphism as default | **Reject** | Do not turn every surface into translucent glass |
| Generic AI imagery | **Reject** | Real work, symbols, original assets |
| Heavy 3D / autoplay video | **Reject for now** | Cost exceeds functional value |

---

## 2. Page-section decisions

### A. Top bar — preserve structure

**Keep:** GRACE · GRIT · GLORY above NAKEBUSEN, The Black Pearl, Powered by WARENA.  
**Refine only:** spacing, alignment, type scale, responsive behaviour.  
**Do not:** rename or restructure the identity hierarchy.

**Current source note:** Floating top bar already implements glass (`backdrop-filter`, translucent background). Research rejects *default* glassmorphism on every surface; the bar may retain a restrained glass treatment if contrast and readability remain strong—do not expand glass to cards, sections, or the commercial panel as a system default.

### B. Hero — first impression unmistakable

**Keep:** “Beautiful Roots. Considered Loc Care.”  
**Strengthen:** typographic composition; authentic loc photography or original brand artwork *if available and approved*.  
**Must remain immediate:** service, location, WhatsApp enquiry.

**Current source note:** Large Georgia serif H1, pearl gradient accent, CSS pearl art mark, primary/secondary actions, mono foot meta already present. Next craft pass is hierarchy polish and optional real photography—not a rewrite of the proposition.

### C. NAKEBUSEN — clarity with character

**Keep:** three published services and prices visually distinct; installation conditions; separate quotation rule; human-confirmation process; FAQs collapsed until requested.

### D. FELOH ecosystem — visualise relationships

Grace / NAKEBUSEN · Grit / WARENA · Glory / GENJE · IKAI research · FELOH Corpus governance.  
Distinguish disciplines through **treatment**, not competing primary brands.

### E. Selected work — evidence as attraction

Each entry: discipline, status, short description, source repository.  
Research plans remain distinguishable from implemented or released work.

### F. Navigation and dock — one coherent system

Top nav, Call button, mobile dock and footer share one visual language.  
Dock assists navigation; it must not duplicate the entire header.

---

## 3. Design system tokens (direction)

### Colour roles

| Role | Domain | Direction |
|------|--------|-----------|
| GRACE | NAKEBUSEN | Charcoal · Ivory |
| GRIT | WARENA | Forest · Clay |
| GLORY | GENJE | Ochre · Earth |
| IKAI | Research | Ivory · Ink |

**Current CSS already uses:** dark forest bg, ivory/ink text, jade, pearl, gold, clay. Align refinements to this grammar; do not introduce a purple/neon AI palette.

### Typography

| Use | Direction | Current baseline |
|-----|-----------|------------------|
| Identity / major headlines | Expressive editorial serif | Georgia / Times |
| Body / services | Highly legible sans | system-ui |
| Technical metadata / status | Monospace | ui-monospace |

### Signature details

- Strong typographic contrast  
- Fine rules and deliberate section numbering  
- Distinctive spacing and alignment  
- Restrained transitions and button feedback  
- Consistent treatment for **ROOTED · SOVEREIGN · OPEN**

---

## 4. Technical quality gates

| Area | Standard |
|------|----------|
| Loading | LCP ≤ 2.5 s (75th percentile) |
| Responsiveness | INP ≤ 200 ms |
| Stability | CLS ≤ 0.1 |
| Touch targets | WCAG 2.2 AA minimum **24 × 24** CSS px; aim **44 × 44** for primary mobile controls |
| Motion | Honour `prefers-reduced-motion` |
| Navigation | Keyboard operable, visible focus, logical reading order |
| Content | Semantic HTML, descriptive headings |
| Mobile | Real small screens and constrained networks |

Core Web Vitals thresholds remain stable in 2026 guidance: LCP 2.5 s, INP 200 ms, CLS 0.1 at the 75th percentile, mobile and desktop scored separately. WCAG 2.2 SC 2.5.8 sets the AA floor at 24 × 24 CSS pixels.

**Architecture preference:** retain lightweight static HTML/CSS. Do not introduce a framework or animation-heavy dependencies for this revision.

---

## 5. What the page must communicate simultaneously

1. **NAKEBUSEN** is a real, accessible loc-care enterprise.  
2. **F3L0H** is the founder identity connecting distinct disciplines.  
3. The work has **inspectable sources**, evidence and continuing practice.

Not: a conventional salon template, a generic software portfolio, or an agency landing page.

---

## 6. Implementation sequence (authorised phases)

| Phase | Work | Production change? |
|-------|------|--------------------|
| 0 | This specification on `main` docs | **No** (this commit) |
| 1 | Mobile/desktop audit of live page vs this spec | No |
| 2 | Token consolidation (type, space, colour, motion) in CSS | Feature branch |
| 3 | Hero + NAKEBUSEN service presentation craft pass | Feature branch |
| 4 | Ecosystem + project archive clarity | Feature branch |
| 5 | Nav / Call / dock / footer coherence | Feature branch |
| 6 | A11y, performance, links, published facts | Checks |
| 7 | Review, merge, deploy, **live inspection** | Only after explicit approval |

**Preserve:** top bar identity language; approved prices and commercial boundaries; ONLY NAKEBUSEN TRANSACTS; research ≠ product labels.

---

## 7. Gap map — research vs current `index.html` (source inspection 2026-12-21)

| Area | Already strong | Next craft opportunity |
|------|----------------|------------------------|
| Top bar identity | GRACE hierarchy, Call 48px target, focus styles | Responsive crowding; limit glass expansion |
| Hero | Serif scale, pearl accent, actions, location path | Optional authentic photography; reduced-motion on pearl animation |
| Services | Distinct rows, prices, enquiry links, FAQs | Visual separation of the three services at small widths |
| Ecosystem | Practice cards | Stronger Grace/Grit/Glory visual differentiation without new logos |
| Work | Meta status, repo links | Clearer RESEARCH vs implemented labelling |
| Motion | Hover micro-interactions | Explicit `@media (prefers-reduced-motion: reduce)` coverage for pearl/orbit |
| Glass | Top bar only (mostly) | Do not spread to commercial card or work grid |

---

## 8. Non-claims

This document does **not** change `index.html`, merge competing redesign PRs, alter prices, enable payments, or assert that Core Web Vitals or WCAG have been measured on the live site in this pass.

**Recommendation locked:** use this research as the design specification for the next revision of the **existing** site. Keep original concepts; make craft, hierarchy and execution exceptional.

---

*End of specification.*
