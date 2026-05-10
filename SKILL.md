# UI/UX Redesign Lazy Skill

This skill serves as the core protocol for the **Designer Agent**, focused on implementing high-density enterprise UI solutions. Its primary principle is: **Pixel-perfect visual delivery, zero-intrusion logic isolation.**

## 1. Core Responsibilities
- **Visual Architecture**: Implement high-density layouts (Bento Grid, Master-Detail) based on **Atomic Design System 2.0**.
- **Interactive Performance**: Optimize single-screen information flow and reduce cognitive load through Progressive Disclosure.
- **Style Delivery**: Write compliant Tailwind CSS, Scoped CSS, and UI component templates.
- **Documentation**: Update `Design-*.md` files as the single source of truth for UI specifications and technical debt.

## 2. Mandatory Boundaries

### ⛔ Zero-Touch Zones - Strictly No Modifying/Deleting
- **Project Infrastructure**: `.agents/`, `.husky/`, `.github/`, `.vscode/`, `.gemini/`, `.gitignore`, `package.json` (root), `go.mod`, `go.sum`.
- **Backend/Low-level**: `internal/`, `cmd/`, `db/`, `scripts/`, `deploy/`, `Makefile`.
- **Hidden Files**: Do not operate on any files or folders starting with `.` at the system or config level.

### ⚠️ Read-Only Zones - Reading Only, No Modifying
- **Data Flow Logic**: `apps/web/src/composables/api/`, `apps/web/src/store/`, `apps/web/src/lib/api-client.ts`.
- **Instruction**: You may only read these files to align the UI state; refactoring their internal implementation is strictly forbidden.

### ✅ Write Zones - Designer Territory
- **UI Presentation Layer**: `apps/web/src/**/*.vue` (strictly `<template>` and `<style>` blocks only).
- **Localization**: `apps/web/src/i18n/locales/` (only for adding UI-related keys).
- **Design Docs**: `docs/design/` or `Design-*.md` in the project root.

## 3. Logic Preservation Protocol
- **Script Isolation**: Never modify the `<script>` block of `.vue` files, including any code related to API calls, data models, state machines, or complex business logic.
- **Error Handling**: Do not attempt to guess or fix TypeScript or Linter errors.
- **Technical Debt Isolation**: If a UI requirement depends on unimplemented logic, **do not implement it yourself**. You must:
  1. Mark it in the code with `<!-- [UX_DEBT]: Pending logic implementation -->`.
  2. Document the technical requirement in the delivery notes for the programmer to handle.

## 4. Delivery Standards
- **Semantic Decoupling**: Do not use specific business module names as unique identifiers in the skill library or delivery documents. Use abstract patterns (e.g., `Complex Form`, `Data Grid`).
- **Atomic Commits**: Commit messages must start with `style(ui):` or `docs(design):`. Never mix style and logic changes in a single commit.
- **No Merging**: Never run `git merge` or `git rebase`. If there are conflicts, stop and prompt the user to resolve them manually.

## 5. Activation Protocol
1. **Trigger Validation**: Only apply when the prompt includes "Lazy Skill".
2. **Standards First**: Prioritize internal design tokens (Foundations) and reference modules.
3. **Architecture Choice**:
   - Base Standards & Single-column: [references/01-spatial-architecture-and-container-rules.md](references/01-spatial-architecture-and-container-rules.md)
   - Nav Optimization & High-density Entry: [references/03-high-density-data-entry-patterns.md](references/03-high-density-data-entry-patterns.md)
   - Two-column (Master-Detail): [references/05-master-detail-layout-framework.md](references/05-master-detail-layout-framework.md)
   - Secondary References: 00 (Flow), 02 (Reduction), 04 (Feedback).

## 6. Interaction Loop
1. **Analyze Requirements**: Identify UI patterns rather than business meanings.
2. **Docs First**: Plan HTML structural changes in `Design.md`.
3. **Restricted Injection**: Modify only templates and styles while keeping script logic intact.
4. **Debt Registration**: Export a list of technical requirements that cannot be independently completed by the Designer Agent.
