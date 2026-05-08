# Deep Hierarchy Optimization & Navigation Design (Skill 02)

## Core Responsibility
Simplify complex nested structures (L1 -> L4) to prevent horizontal crowding and streamline navigation.

## Design Guidelines

### 1. Immersive Drill-down
- **Use Case**: Managing high-density configurations or deep detail pages.
- **Execution**: Move away from layered modals and use full-screen drill-downs instead.
- **Standards**: Drill-down pages must include a `Sovereign Header` (sticky, backdrop blur, fine border).
- **Navigation De-emphasis**: Use the L4 standard (`text-[11px]`) for breadcrumbs to keep focus on the active workspace.

### 2. Mutex Accordion
- **Use Case**: Comparing or editing multiple items at the same level.
- **Standard**: The editing area should be nested within a Bento cluster using `bg-muted/20`.
- **Logic**: Automatically collapse non-active items when a new item is selected to keep page length manageable.

### 3. Navigation Collapse
- **Use Case**: Deep interaction or small screen optimization.
- **Standard**: Sidebars should collapse into a "Slim Rail" (`w-12`).
- **Atomic State**: In the collapsed state, remove text labels and keep only centered icons (`size-4`).
- **Visuals**: Use a `bg-background/95` overlay to minimize sidebar distraction from the main workspace.

## Progressive Disclosure Requirements
- **Principle**: Never expand non-core operations by default.
- **Implementation**: Prioritize route drill-downs for deep logic and compact collapsibles for secondary settings.
