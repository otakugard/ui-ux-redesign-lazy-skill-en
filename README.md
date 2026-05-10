# UI/UX redesign lazy skill

B2B software often gets messy when there are too many nested layers or cluttered forms. This is a set of rules for AI agents. It helps them build dense enterprise interfaces that stay clean and don't interfere with your underlying code.

The goal is to provide high-quality visual updates while keeping the AI away from your business logic.

**Real-world usage**: This project handles the UI for [Memoh](https://github.com/memohai/Memoh). (This toolkit is an independent resource; not an official endorsement by the project.)

## Features

- **Layout control**: We use fixed breakpoints and 1px borders instead of shadows to manage space.
- **Hierarchy reduction**: We flatten deep navigation levels using drill-downs and accordions.
- **Dense inputs**: Compact form standards make data entry more efficient.
- **Logic isolation**: Strict boundaries prevent the AI from modifying backend code or state management.
- **Automatic docs**: Your design documentation stays updated as the UI changes.

## The workflow

The agent follows a specific process to avoid making assumptions:

1. **Setup**: The agent asks for your requirements and wireframes before it writes any code.
2. **Review rounds**: You guide the development from the layout level down to individual buttons.
3. **Audit**: A final check ensures there are no placeholders or technical issues left behind.

## Protocols
- `01-Spatial standards`: Rules for fonts, borders, and containers.
- `02-Navigation`: Guidelines for simplifying complex menus.
- `03-Data entry`: Standards for buttons and form fields.
- `04-Feedback`: How to display errors and loading states.
- `05-Master-detail`: Frameworks for two-column views.

## Usage

This requires **shadcn/ui** and **Tailwind CSS**.

1. Add this folder to your Gemini CLI skills.
2. Use this phrase to start:
   ```bash
   gemini "Apply Lazy Skill to my current page"
   ```

## License
Public domain ([The Unlicense](LICENSE)).
