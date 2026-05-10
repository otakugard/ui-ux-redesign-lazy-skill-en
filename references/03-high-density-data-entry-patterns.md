# High-Density Components & Data Entry (Skill 03)

## Core Responsibility
Define minimalist, high-efficiency interactive controllers and form standards to ensure a distraction-free data entry process.

## Component Standards

### 1. Buttons
- **Standard Button (Primary Action)**: `h-8 text-xs font-medium px-4 shadow-none`.
- **Micro Button (Micro Action)**: `h-7 px-3 text-[10px]` or the ultra-compact `h-5 px-2 text-[9px]`.
- **Ghost Button**: `variant="ghost" h-7 text-muted-foreground hover:text-foreground`.

### 2. Inputs
- **Standard Input**: `h-8 text-xs bg-transparent border-border rounded-md shadow-none`.
- **Search Bar**: `pl-8 h-8 text-xs` with a left-aligned icon.
- **Switch**: Scale to `90%` or `75%` (micro) to maintain visual lightness.

### 3. Indicators & Feedback
- **Micro Badges**: `h-5 text-[10px] px-1.5 rounded-full`.
- **Status Dots**: `size-2 rounded-full` (physical pixel origin).
- **Dirty Indicators**: Append `*` to labels or display a `size-1.5` silent update dot on the right.

## Entry Logic

### 1. Interaction Friction
- **Destructive Actions**: Isolate with physical distance (e.g., `mt-8`).
- **Confirmation**: Destructive actions must be bound to a Popover confirmation box.

### 2. Progressive Disclosure
- **Default Hidden**: Advanced options and secondary fields are collapsed by default.
- **On-Demand Reveal**: Use `Compact Collapsibles` or `Popovers` for low-frequency operations to prevent form fatigue and cognitive overload.
- **Inline Editing**: Prioritize in-place editing or overlays to reduce unnecessary page navigation.
