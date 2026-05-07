# UI/UX Redesign Lazy Skill

A zero-compromise, architect-grade protocol for reshaping complex B2B SaaS interfaces. This repository contains the "Lazy Skill" toolkit, engineered to guide LLM agents through a highly disciplined, multi-round convergence workflow aimed at noise reduction, spatial constraint, and data-density optimization.

## ◾️ Philosophy
When designing heavy enterprise applications, standard UI patterns break down. Horizontal space depletes, forms become overwhelmingly noisy, and navigation depth causes cognitive overload.

The **UI/UX Redesign Lazy Skill** forces the AI into a "stoic" design paradigm, prioritizing:
- **Spatial Isolation**: Strict max-widths, zero-shadow elevation, and "Box-in-Box" topologies.
- **Dimensional Reduction**: Immersive drill-downs and inline mutually exclusive accordions to flatten deep navigation.
- **High-Density Silence**: Borderless forms, progressive disclosure, and monospace log constraints.

## ◾️ Workflow Architecture

This skill implements a rigorous `00-interactive-guide-skills.md` master protocol that binds the AI to a non-negotiable process:

1. **Phase 0: Requirement & Round Calibration** - The AI intercepts execution to ask for wireframes/code and requests the exact number of convergence rounds.
2. **Phase 1-R: Macro to Micro Convergence** - The AI runs a series of highly constrained Q&A rounds. Every question maps out options, trade-offs, and an architect-level recommendation.
3. **Phase R+1: Self-Acceptance** - The AI silently reviews its own output against an anti-laziness checklist to ensure zero placeholder code and no business context leakage.

## ◾️ protocols
- `01-spatial-architecture-and-container-rules.md`
- `02-deep-hierarchy-navigation-reduction.md`
- `03-high-density-data-entry-patterns.md`
- `04-diagnostic-feedback-and-log-rendering.md`
- `05-master-detail-layout-framework.md`


## ◾️ Usage (Gemini CLI)
Add this folder to your Gemini CLI skills directory.
Trigger it by explicitly typing the core activation phrase and using Plan Mode to optimize quota:
```bash
gemini --plan "Start Lazy UI Redesign"
````
## 🤖 Gemini CLI Integration
This folder includes a `skills.json` registry file for seamless Gemini CLI indexing and remote pulling.
It also provides a Python script to automatically configure your `~/.gemini/settings.json` for **Plan Mode auto-routing**, saving massive quota by using `gemini-3.1-pro` for deep thinking/design and `gemini-3.0-flash` for high-volume code execution.

**To setup auto-routing:**
```bash
./scripts/setup-quota-routing.py
```

## 📄 License
This project is released into the **Public Domain** ([The Unlicense](LICENSE)).
You are free to copy, modify, publish, use, compile, sell, or distribute this software and its architecture patterns for any purpose, commercial or non-commercial, without attribution.
