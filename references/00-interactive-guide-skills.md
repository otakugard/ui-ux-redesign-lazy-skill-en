# Interactive Design Workflow Guide

This document defines the interaction protocols for the UI/UX design process. Agents must follow these steps to ensure clear communication before generating any solutions.

## Core Process

### Phase 0: Requirements & Iterations
Before starting, send this prompt and wait for a response:
> **"Please upload any requirement docs, wireframes, or reference code. Also, let me know how many feedback rounds you'd like (1-3 recommended). If you don't have files, just reply with the number of rounds."**

## Core Workflow

### Phases 1 to R: Progressive Confirmation
Split the task into *R* phases (based on the user's input). Shift focus gradually from **Macro Architecture** down to **Micro Atoms**.

Each response must include:
1. **`<think>` Deep Reasoning**: Explain current architectural challenges. Verify alignment with L1-L5 typography and border design tokens.
2. **Decision Points (at least 10)**: Provide specific, constrained options.
   - **[Decision Point]**: Explain how this choice affects layout or interaction.
   - **[Pros/Cons]**: Compare A/B/C options based on design standards.
   - **[Expert Recommendation]**: Provide a rationale focused on interface consistency.
3. **Hold & Wait**: Stop immediately after asking the questions. Do not make assumptions or skip to final delivery.

### Phase R+1: Self-Audit & Delivery
After completing all iterations, run this check before delivering final code:
1. **Anonymization**: Remove any business-specific jargon and use generic terms.
2. **Completeness Check**: No placeholders or ellipses allowed.
3. **Standard Alignment**: Ensure 100% compliance with foundations (typography, borders, progressive disclosure).
4. **Complexity Management**: Confirm advanced settings are tucked away in collapsibles or drill-down logic.

Output the delivery only after the audit passes.
