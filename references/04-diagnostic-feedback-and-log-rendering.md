# Diagnostic Feedback & Status Monitoring (Skill 04)

## Core Responsibility
Standardize feedback styles for async tasks, network states, and system logs. Ensure technical info is clear without cluttering the core UI.

## Feedback Standards

### 1. Status Indicators (Dots)
- **Standard**: `size-2 rounded-full`. No blinking or breathing animations.
- **Semantics**:
  - **Healthy**: `bg-foreground` (Black/White).
  - **Error**: `bg-destructive` (Red).
  - **Warning**: `bg-orange-500` (Orange).
  - **Pending**: `bg-muted-foreground/40` (Gray).

### 2. Log Isolation
- **Layout**: Keep technical logs physically separated from the main workspace.
- **Style**: Use a `bg-muted/10` background with high-density borders (`border-border/40`).
- **Positioning**: Anchor diagnostic panels to the bottom or viewport edges; they should not scroll with the page.

### 3. Stack Traces
- **Typography**: Strictly use monospace fonts: `font-mono text-[11px]`.
- **Interaction**: Display a single-line summary by default (L4 standard). Use "click-to-expand" for full stack traces.

## Progressive Disclosure Requirements
- **Log Details**: Hide depth by default. Only reveal full traces or error details upon interaction.
- **Live Monitoring**: Show detailed diagnostic consoles only when an anomaly is detected or when explicitly activated by the user.
