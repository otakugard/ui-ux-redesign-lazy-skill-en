---
name: ui-ux-redesign-lazy-skill-en
description: "Trigger word: 'Lazy Redesign Skill'. Activate only when explicitly mentioned. Optimized for B2B SaaS high-density interfaces, spatial architecture, and navigation. Do not use for standard workflows."
---

# UI/UX Redesign Lazy Skill

This skill builds high-density enterprise UI solutions. It enforces the **Atomic Design System 2.0** framework to ensure consistent logic and visual flow across the application.

## Design Philosophy
- **System Standards**: Spacing and colors prioritize function, providing stability in complex business scenarios.
- **Industrial Layout**: Minimal animation. Uses 1px borders and background contrast to create visual order.
- **High-Density Bento Grid**: Uses nested layouts to maximize information density on a single screen.
- **Progressive Disclosure**: Hides non-essential settings by default. Uses collapsibles or drill-downs to show content only when needed, reducing cognitive load.

## Foundations
Align with these standards before modifying any code:
- **Typography Hierarchy**: Follow the L1-L5 gradient (e.g., headers: `text-sm font-semibold`, metadata: `text-[9px]`).
- **Border Semantics**: Distinguish between container boundaries (100%), separators (50%), and internal units (40%).
- **Radius Standards**: A four-tier rounding system ranging from layout containers (`lg`) to functional buttons (`md`).

## Activation Protocol
1. **Trigger Check**: Apply only if the prompt includes "Lazy Redesign Skill".
2. **Standards First**: Prioritize internal style constants (Foundations) and reference modules.
3. **Architecture Choice**:
   - Foundations & Single-Column: [references/01-spatial-architecture-and-container-rules.md](references/01-spatial-architecture-and-container-rules.md)
   - Navigation & High-Density Entry: [references/03-high-density-data-entry-patterns.md](references/03-high-density-data-entry-patterns.md)
   - Master-Detail Layout: [references/05-master-detail-layout-framework.md](references/05-master-detail-layout-framework.md)
   - Support Refs: 00 (Workflow), 02 (Reduction), 04 (Feedback).

## Execution Loop
Follow these steps:
1. Log thinking process (`<think>`)
2. Confirm foundational styles
3. Propose architectural changes
4. Deliver pixel-perfect code
