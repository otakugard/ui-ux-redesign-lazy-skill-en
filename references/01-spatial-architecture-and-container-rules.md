# Spatial Architecture & Container Rules (Skill 01)

## Foundations

### 1. Typography Hierarchy
- **L1 (Page Title)**: `text-sm font-semibold`
- **L2 (Card Header)**: `text-xs font-medium`
- **L3 (Body/List Item)**: `text-sm font-normal`
- **L4 (Auxiliary/Description)**: `text-[11px] text-muted-foreground`
- **L5 (Label/Metadata)**: `text-[10px]` or `text-[9px]` (for data indicators).
- **Code (Monospace)**: `font-mono text-[11px]`.

### 2. Border Semantics
- **Container Boundary (100%)**: `border-border`.
- **Secondary Separator (50%)**: `border-border/50` (e.g., bottom line of a sticky header).
- **High-Density Divider (40%)**: `border-border/40` (e.g., small internal units within a Bento grid).

### 3. Radius Gradient
- **Layout Container**: `rounded-lg` (e.g., sidebar, main workspace).
- **Standard Component**: `rounded-md` (e.g., cards, inputs, standard buttons).
- **Small Elements**: `rounded` (e.g., micro labels, list items).
- **Functional Circles**: `rounded-full` (e.g., status dots, avatars).

---

## Core Design Principles
1. **Fully Flat UI**: Remove all shadows (`shadow-none`). Establish hierarchy using background color shifts (e.g., `bg-muted/20`) and 1px borders.
2. **Minimal Feedback**: Interactive feedback is limited to `bg-accent` color changes. Avoid scaling, moving, or glowing effects.
3. **Primary Color Restraint**: Use the `primary` color only for core confirmation buttons or key indicators. Default to `foreground` for general actions.
4. **Bimodal Elevation**: No elevation by default. Only popovers or toasts are allowed to use `shadow-md/lg`.
5. **Progressive Disclosure**: Hide advanced configurations by default. Use lightweight collapsibles or drill-downs to keep the interface clean while providing depth as needed.

---

## Spatial Layout
- **Viewport Constraints**: Default to `max-w-2xl mx-auto` to prevent information from feeling scattered on wide screens.
- **Sticky Header**: `sticky top-0 bg-background/95 backdrop-blur z-30` paired with `border-b/50`.
- **Bento Grid Architecture**: Employs a "box-within-a-box" nested structure.
  - **Cluster (Group)**: `bg-muted/20 p-4 border rounded-md`.
  - **Cell (Unit)**: `bg-background p-3 border border-border/60 rounded-md`.
