# Spatial Architecture & Container Standards (Skill 01)

## Foundations

### 1. Typography Hierarchy
- **L1 (Page Title)**: `text-sm font-semibold`
- **L2 (Card Title)**: `text-xs font-medium`
- **L3 (Body/List)**: `text-sm font-normal`
- **L4 (Helper/Description)**: `text-[11px] text-muted-foreground`
- **L5 (Badge/Metadata)**: `text-[10px]` or `text-[9px]` (technical data).
- **Code (Mono)**: `font-mono text-[11px]`

### 2. Border Semantics
- **Container Boundary (100%)**: `border-border`
- **Secondary Divider (50%)**: `border-border/50` (e.g., sticky header bottom line).
- **High-Density Divider (40%)**: `border-border/40` (e.g., inner Bento units).

### 3. Radius Standards
- **Layout Containers**: `rounded-lg` (Sidebars, Main Workspace).
- **Standard Components**: `rounded-md` (Cards, Inputs, Standard Buttons).
- **Micro Elements**: `rounded` (Micro-badges, list items).
- **Functional Circular**: `rounded-full` (Status dots, Avatars).

---

## Core Design Principles
1. **True Flat UI**: Remove all shadows (`shadow-none`). Hierarchy is established via background contrast (e.g., `bg-muted/20`) and 1px borders.
2. **Minimal Feedback**: Interactive feedback is limited to `bg-accent` color shifts. No scaling, transforms, or glow effects.
3. **Primary Color Scarcity**: Use `primary` color only for critical confirmation buttons or key indicators. General actions default to `foreground`.
4. **Bimodal Elevation**: Zero elevation by default. Only Popovers or Toasts may use `shadow-md/lg`.
5. **Progressive Disclosure**: Hide advanced settings by default. Use lightweight Collapsibles or Route Drill-downs to keep the interface clean.

---

## Spatial Layout
- **Viewport Constraints**: Default to `max-w-2xl mx-auto` to prevent information dispersion on wide screens.
- **Sticky Header**: `sticky top-0 bg-background/95 backdrop-blur z-30` with `border-b/50`.
- **Bento Grid Architecture**: Uses "Box-in-Box" nesting.
  - **Cluster (Outer)**: `bg-muted/20 p-4 border rounded-md`.
  - **Cell (Inner)**: `bg-background p-3 border border-border/60 rounded-md`.
