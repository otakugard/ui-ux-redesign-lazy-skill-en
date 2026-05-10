# Deep Hierarchy Optimization & Navigation Design (Skill 02)

## Core Responsibility
Manage interface dimensionality reduction for complex nesting (L1 -> L4), optimizing navigation to prevent horizontal crowding.

## Design Guidelines

### 1. Immersive Drill-down
- **Application**: For high-density configurations or deep detail pages.
- **Execution**: Move away from layered stacking; use full-screen drill-downs instead.
- **Standards**: Drill-down pages must feature a `Sovereign Header` (sticky, backdrop blur, thin border).
- **Navigation Weakening**: Use L4 standards (`text-[11px]`) for breadcrumbs to keep the visual focus on the active workspace.

### 2. Mutex Accordion (Exclusive Expansion)
- **Application**: For comparing or editing multiple items at the same level.
- **Standards**: Wrap the editing container within a `bg-muted/20` Bento cluster.
- **Logic**: Automatically collapse non-focused items when a new one is activated to keep the page length manageable.

### 3. Navigation Rail Collapse
- **Application**: Deep interactions or mobile/small screen adaptation.
- **Standards**: The sidebar must collapse into a `Slim Rail` (`w-12`).
- **Atomic**: Remove text labels in collapsed mode; center icons (`size-4`) only.
- **Visuals**: Use a `bg-background/95` overlay to minimize sidebar distraction from the main workspace.

## Progressive Disclosure Requirements
- **Principle**: Non-core operations must never be expanded by default.
- **Methods**: Prioritize route drill-downs for deep logic and Compact Collapsibles for secondary settings.
