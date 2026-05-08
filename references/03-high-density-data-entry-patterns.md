# High-Density Components & Data Entry (Skill 03)

## Core Responsibility
Define minimalist, high-efficiency interactive controllers and form standards to ensure a distraction-free data entry process.

## Component Standards
### 1. Buttons
- **Standard Button (Primary Action)**: `h-8 text-xs font-medium px-4 shadow-none`.
- **Micro Button (Micro Action)**: `h-7 px-3 text-[10px]` or even smaller `h-5 px-2 text-[9px]`.
- **Ghost Button**: `variant="ghost" h-7 text-muted-foreground hover:text-foreground`.

### 2. Form Inputs
- **Standard Input**: `h-8 text-xs bg-transparent border-border rounded-md shadow-none`.
- **Search Bar**: `pl-8 h-8 text-xs` with a left-aligned icon.
- **Switch**: Defaults to `scale-90` or `scale-75` (micro) to maintain a lightweight visual profile.

### 3. Indicators & Feedback
- **Micro Badges**: `h-5 text-[10px] px-1.5 rounded-full`.
- **Status Dots**: `size-2 rounded-full` (physical origin).
- **Dirty Indicators**: Add a `*` after labels or show a silent `size-1.5` update dot on the right.

## Entry Logic

### 1. Interaction Friction
- **Destructive Actions**: Isolate using physical distance (e.g., `mt-8`).
- **Double Confirmation**: Destructive operations must be bound to a confirmation popover.

### 2. Progressive Disclosure
- **Hidden by Default**: Advanced options and secondary fields are collapsed.
- **On-Demand Visibility**: Use compact collapsibles or popovers for low-frequency actions to avoid overwhelming users with long forms.
- **Inline Editing**: Prefer in-place editing or floating layers to minimize page jumps.
