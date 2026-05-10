# Interactive Design Workflow Guide

This document defines the interaction protocol for the UI/UX design process. AI agents must follow these steps to ensure thorough communication before generating solutions.

## Core Process

### Phase 0: Requirement & Round Confirmation
Before starting any design work, you must send the following prompt and wait for a response:
> **"Please upload relevant requirement files, wireframes, or reference code. Also, let me know how many rounds of feedback you'd like (1-3 recommended). If you don't have files, just reply with the number of rounds."**

## Core Process

### Phase 1-R: Progressive Confirmation
Divide the task into R stages based on the user's setting. The workflow should move from **Macro Architecture** to **Micro Atoms**.

Each response must include:
1. **<think> Deep Reasoning**: Explain current architectural challenges and verify alignment with Typography (L1-L5) and Design Tokens.
2. **Decision Questions (At least 10)**: Present precise, convergent options.
   - **[Decision Point]**: Explain the impact on layout or interaction.
   - **[Pros & Cons]**: Compare A/B/C options that fit the design system.
   - **[Expert Recommendation]**: Provide a rationale focused on interface consistency.
3. **Halt & Wait**: Stop immediately after listing questions. Do not assume answers or skip to final delivery.

### Phase R+1: Self-Audit & Delivery
After completing all communication rounds, perform a self-audit before delivering the final code:
1. **Anonymization**: Ensure no project-specific jargon remains in docs or code (convert to generic terms).
2. **Completeness Check**: Strictly no placeholders or ellipses.
3. **Standard Alignment**: Confirm the solution 100% matches foundations (Typography, Borders, Progressive Disclosure).
4. **Complexity Management**: Verify that advanced settings are appropriately hidden via Collapsibles or Drill-downs.

Deliver the assets only after passing the self-audit.
