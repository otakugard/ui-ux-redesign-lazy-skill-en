# Master-Detail Layout Framework (Skill 05)

## Core Responsibility
Define standard "Navigation-Detail" (Master-Detail) architectures, ensuring both sides are perfectly aligned in scale and interaction.

## Layout Standards

### 1. Physical Constraints
- **Global Container**: `max-w-4xl mx-auto flex gap-6` (total width 896px).
- **Master Rail (Navigation)**: `w-60` (240px) fixed width, with 1px fine border and `rounded-lg`.
- **Detail Workspace**: `flex-1` to fill remaining space, also with borders and rounded corners.

### 2. Rail Details
- **List Items**: `px-3 py-1.5 text-xs rounded-md transition-colors`.
- **Selected State**: `bg-accent/60 text-foreground font-medium`.
- **Header Structure**: `p-3 pb-2 border-b/50` to lock the title in place.

### 3. Workspace Sovereignty
- **Sovereign Header**: Must include breadcrumbs or a main title, with core action buttons anchored on the right.
- **Button Constraints**: Recommended minimum width of `min-w-24` for primary call-to-action (CTA) buttons.

## Progressive Disclosure Requirements
- **Workspace Tiers**: The detail area should be segmented by priority. Low-frequency configurations remain collapsed by default.
- **Action Concealment**: Complex bulk management or configuration entries should be tucked away in a dropdown menu within the `Sovereign Header`.
