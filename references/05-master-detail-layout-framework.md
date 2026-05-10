# Master-Detail Layout Framework (Skill 05)

## Core Responsibility
Define a standard Master-Detail architecture. Ensure both navigation and detail areas are perfectly aligned in scale and interactive behavior.

## Layout Standards

### 1. Physical Constraints
- **Global Container**: `max-w-4xl mx-auto flex gap-6` (total width: 896px).
- **Master Rail (Nav)**: Fixed `w-60` (240px) width with a 1px border and `rounded-lg`.
- **Detail Workspace**: `flex-1` to fill the remaining space, also with borders and rounded corners.

### 2. Rail Details
- **List Items**: `px-3 py-1.5 text-xs rounded-md transition-colors`.
- **Selected State**: `bg-accent/60 text-foreground font-medium`.
- **Header Structure**: `p-3 pb-2 border-b/50` to lock the title position.

### 3. Workspace Sovereignty
- **Sovereign Header**: Must include breadcrumbs or a primary title. Anchor core action buttons to the right.
- **Button Constraints**: Main Call-to-Action (CTA) buttons should be at least `min-w-24`.

## Progressive Disclosure Requirements
- **Segmentation**: Divide the right detail area into sections based on importance. Fold low-frequency settings by default.
- **Action Concealment**: Tuck complex batch management or advanced configuration entries into a Dropdown Menu within the Sovereign Header.
