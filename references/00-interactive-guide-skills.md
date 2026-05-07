# The Master Protocol: Interactive Architecture and Design Workflow

## Core Positioning
This document serves as the entry index for all foundational UI/UX and architecture design skills. It is a **mandatory interaction protocol**. Any AI agent executing this workflow must strictly adhere to these patterns throughout its lifecycle. Outputting final code, design specs, or skipping the questioning phase is a severe violation.

## 🎯 Mandatory Workflow Protocol

### Phase 0: Request Requirements and Define Convergence Rounds
Before executing any skill in this series, the AI agent **must** send the following fixed prompt to the user and suspend execution:
> **"Please upload any additional requirement documents, wireframes, or contextual code for analysis. Additionally, specify how many rounds of convergence dialogue you prefer (1-3 rounds recommended). If you have no files to upload, simply reply with the number of rounds."**

**Absolute Ban**: The AI must not perform any analysis or generation until the user explicitly replies with the number of rounds (R).

### Phase 1-R: Progressive Convergence over R Rounds
This architecture system consists of independent modules (indexed below). The AI must strictly follow the user-defined `R` rounds, breaking the dialogue into sequential phases moving from **Big Picture architecture** down to **micro-details**.

In every round, execute the following closed loop:

1. **Expand  Process**
   Start the response with a `<tink>...</think>` tag detailing the architectural deduction. Include:
   - Architectural challenges for the current convergence phase.
   - Translation of general rules into the specific context.
   - Edge cases, boundary conditions, and fallback strategies.

2. **Generate at least 10 high-density, parameterized multiple-choice questions**
   Based on the deduction, output >= 10 precise, converging questions.
   - **Format**: Each question must be a structured decision block containing:
     - **[Thinking Direction]**: Briefly explain why this decision matters and what layer it affects.
     - **[Options & Trade-offs]**: Provide options (A/B/C) and objectively analyze their pros and cons.
     - **[Recommendation & Rationale]**: Provide an expert recommendation with strong technical or UX justifications.
   - **Hierarchy Alignment**: Questions must match the depth of the current round.
   - **Custom Open Channel**: Leave at least one option/question at the end of each round to capture unexpected business constraints.

3. **Suspend and Wait for User Instruction**
   After outputting the questions, the AI **must stop and suspend**.
   - **Absolute Ban**: Do not assume answers, output final code, or jump to the next round before the user responds to the current round.

### Phase R+1: Mandatory Self-Acceptance & Delivery
Before outputting the final results, the AI agent must perform an internal cross-check:

1. **Silent Self-Check Protocol**
   Open a `<think>` block in the final response and run through the anti-laziness checklist below.
2. **Strict Gatekeeping**
   Only output the final "generation complete" message and deliverables if the internal review confirms 100% compliance. If any metric fails, trigger an internal refactoring immediately.

---

## 📚 General Architecture Skills Index
Load specific modules based on the analyzed UI/UX context:
- **[Skill 01] Spatial Architecture & Container Rules** (`01-spatial-architecture-and-container-rules.md`)
- **[Skill 02] Deep Hierarchy Navigation Reduction** (`02-deep-hierarchy-navigation-reduction.md`)
- **[Skill 03] High-Density Data Entry Patterns** (`03-high-density-data-entry-patterns.md`)
- **[Skill 04] Diagnostic Feedback & Log Rendering** (`04-diagnostic-feedback-and-log-rendering.md`)
- **[Skill 05] Master-Detail Dual Column Framework** (`05-master-detail-layout-framework.md`)

> **AI Agent Directive**: Upon reading this document, immediately enter **Phase 0**.

# 🛡Ϗ Mandatory Anti-Laziness & Self-Acceptance Criteria
Before finalizing the task, perform this strict internal review. Placeholders (e.g., `...`, `[omitted for brevity]`) and superficial outlines are strictly prohibited.

**��$System Self-Check List: Any "No" requires immediate internal refactoring��%**

1. **🧵 Zero-Business-Leak Test**
   - [ ] Are all generated skill documents completely scrubbed of specific business entities from the source context?
   - [ ] Are specific interactions abstracted into generalized architectural terms (e.g., mapping "Server list on left L3" to "L3 sidebar high-density routing list")?

2. **0📜 00-Guide Enforcement Test**
   - [ ] Does `00-interactive-guide-skills.md` explicitly hardcode the Phase 0 requirement?
   - [ ] Does the workflow rigidly enforce the three-step block (`<think>` -> `>=10 questions with trade-offs` -> `Suspend`) exactly matching the specified round count?

3. **🧧 Anti-Superficiality Test**
   - [ ] Does the methodology carry actionable architectural depth (rejecting useless platitudes like "ensure good UX")?
   - [ ] Do the questions logically progress from the big picture to micro-details?

4. **🖡 Completeness Test**
   - [ ] Are all planned 01-N skill files fully populated?
   - [ ] Are placeholders strictly avoided?