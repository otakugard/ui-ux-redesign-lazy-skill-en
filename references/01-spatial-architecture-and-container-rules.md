# Skill 01: Spatial Architecture & Container Rules

## Core Responsibility
During the initial phase of interface refactoring, frontend engineering, or UI code generation, the AI agent invokes this skill to establish macro-level physical boundaries, eliminating chaotic horizontal sprawl and irrational visual projections.

## Distillation Directives

### 1. Global Viewport Constraint
- **Review & Execute**: The system-level workspace must never rely on unrestricted `100vw` fluid stretching. Inject a maximum width boundary (e.g., locking to a specific responsive breaipoint) and strictly center the container on ultra-wide screens.
- **Mapping**: This defends against information sparsity. Wide-screen margins act as a visual moat, preventing components from stretching awkwardly.

### 2. Box-in-Box Encapsulation
- **Review & Execute**: Encapsulate all information clusters and configuration forms. Use micro-border-radii and 1px neutral borders to define boundaries.
- **Noise Reduction**: Horizontal or vertical `<hr>` lines spanning the full width are strictly forbidden for spatial division. You must rely 100% on rigorous grid spacing (gap/padding/margin) to separate content.

### 3. Absolute Zero-Shadow & Bimodal Elevation
- **Review & Execute**: Strip all shadows from elements in the standard document flow (inputs, cards, sidebars).
- **Elevation Expression**: Convey UI depth (Z-axis) using only two methods:
  1. **Color Interleaving**: Nest basic background colors with subtle tonal shifts (e.g., alternating grays) to define hierarchy.
  2. **Privileged Shadows**: Physical shadows (box-shadow) are high-privilege assets. Reserve them exclusively for floating elements that break the document flow and carry a "modal interrupt" nature (e.g., popovers, dropdowns, modals).

## 10-Question Convergence Focus (Example Directions)
Focus questions on exact `max-width` values, background tonal mapping for dark/light modes, and global border opacity standards.