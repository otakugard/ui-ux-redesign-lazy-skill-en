# UI/UX Redesign Lazy Skill

![](https://img.shields.io/badge/version-v0.1.0--alpha-orange)
![](https://img.shields.io/badge/license-Unlicense-blue)
![](https://img.shields.io/github/stars/otakugard/ui-ux-redesign-lazy-skill-en?style=social)
![](https://img.shields.io/github/forks/otakugard/ui-ux-redesign-lazy-skill-en?style=social)
![](https://img.shields.io/github/last-commit/otakugard/ui-ux-redesign-lazy-skill-en?color=green)
![](https://img.shields.io/github/issues/otakugard/ui-ux-redesign-lazy-skill-en?color=yellow)

B2B SaaS interfaces often collapse under their own complexity—deep nesting, horizontal sprawl, and noisy forms. This toolkit is a disciplined protocol for AI Agents to build high-density enterprise UIs that actually work. 

It moves away from "generic UX" and towards a stoic, architect-grade design system.

**Real-world tested**: This UI/UX workflow engine is currently powering the production interface of [Memoh](https://github.com/memohai/Memoh). (This toolkit is an independent resource; not an official endorsement by the project.)

## Key Features

- **Spatial Constraint**: No more fluid stretching. We lock layouts to tight breakpoints, kill shadows, and use 1px borders with tonal shifts to create depth.
- **Hierarchy Reduction**: We flatten L4+ nested systems using immersive drill-downs and mutex accordions to recover horizontal space.
- **High-Density Inputs**: A "borderless-until-hover" paradigm that makes massive configuration sets breathable.
- **Dual-Model Relay**: Includes a script to automatically route Gemini CLI "Thinking" phases to Pro and "Execution" phases to Flash, cutting quota usage without sacrificing quality.

## The Workflow

We don't let the AI guess. It follows a strict feedback loop:

1. **Alignment (Phase 0)**: The agent stops and asks for your wireframes and the number of feedback rounds you want.
2. **Convergence (Phases 1-R)**: From macro architecture to micro atoms. Each round presents 10+ decision points with pros, cons, and expert recommendations.
3. **Audit (Phase R+1)**: A final self-check to ensure zero placeholders and total compliance with design tokens.

## Protocols
- `01-Spatial Architecture`: Borders, typography, and container rules.
- `02-Hierarchy Optimization`: Flattening nested navigation.
- `03-Data Entry Patterns`: Minimalist controller standards.
- `04-Diagnostic Feedback`: Clean logs and async state rendering.
- `05-Master-Detail Framework`: Scale-locked dual-column layouts.

## Usage

**Prerequisite**: This toolkit is built for **shadcn/ui**. You'll need it set up in your project for these patterns to work.

1. Add this folder to your Gemini CLI skills.
2. Trigger it in Plan Mode:
   ```bash
   gemini --plan "Start Lazy Redesign Skill"
   ```
3. Enable auto-routing to save quota:
   ```bash
   ./scripts/setup-quota-routing.py
   ```

## License
Public domain ([The Unlicense](LICENSE)). No strings attached.
