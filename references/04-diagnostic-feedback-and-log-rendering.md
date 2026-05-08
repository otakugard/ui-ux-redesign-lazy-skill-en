# Diagnostic Feedback & Status Monitoring (Skill 04)

## Core Responsibility
Standardize feedback for async tasks, network status, and system logs to keep technical info clear without cluttering core business flows.

## Feedback Standards

### 1. Status Indicators
- **Standard**: `size-2 rounded-full`. Avoid flashing or breathing animations.
- **Semantics**:
  - **Healthy**: `bg-foreground` (black/white).
  - **Error**: `bg-destructive` (red).
  - **Warning**: `bg-orange-500` (orange).
  - **Pending**: `bg-muted-foreground/40` (gray).

### 2. Log Isolation
- **Layout**: Technical logs must be strictly separated from the operation area.
- **Styling**: Use `bg-muted/10` background and align borders with high-density standards (`border-border/40`).
- **Position**: Diagnostic panels are typically pinned to the bottom or viewport edges and do not scroll with the page.

### 3. Stack Trace Presentation
- **Typography**: Enforce monospace `font-mono text-[11px]`.
- **Interaction**: Show only a single-line summary initially. Expand the full stack in-place when clicked.

## Progressive Disclosure Requirements
- **Log Details**: Default to a single-line summary. Click to expand full stack traces or error details in-place.
- **Real-time Monitoring**: Show detailed diagnostic consoles only when an anomaly is detected or if manually activated by the user.
