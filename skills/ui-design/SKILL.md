---
name: ui-design
description: Frontend design rules for web UIs covering layout, typography, color, motion and UX laws, plus the tells that make a UI look AI-generated. Use when building, restyling, reviewing or animating the visual side of a web interface (pages, components, CSS, Tailwind, transitions), when choosing fonts, colors or a design system, and when asked to audit, polish or unslop an existing frontend.
---

# UI design

Rules for interfaces that look designed rather than generated. The details and code live in `references/`. Each rule has a stable id (S = anti-slop, L = layout, T = typography, C = color, M = motion, U = UX laws). Cite the ids in reviews and audit reports.

The project's design system, its established patterns and the user's explicit choices win over these defaults. When adding to an existing UI, match what is there; change existing patterns only in audit mode. Break a rule only for a reason you can state.

## Pick the mode

- **Build:** new UI, or changes to existing UI. Follow "Before building", apply the defaults below, open references whose trigger matches, and finish with the self-review.
- **Audit:** the user asks to audit, polish, clean up or unslop an existing frontend. Read `references/audit.md` and follow its checklist.

## References

Read a reference in full when its trigger matches the task. Skip the ones that don't.

- `references/anti-slop.md`: generating a new page, section, landing page or app shell; reviewing anything AI-generated; choosing fonts and colors. Lists the tells and how to start from a design system.
- `references/layout.md`: composing a screen; spacing, grouping, cards, buttons, dialogs, hit areas, heroes, full-height sections.
- `references/typography.md`: headings, body text, tabs, labels, links, numbers, truncation, icons next to text.
- `references/color.md`: palettes, tokens, borders, neutrals, gradients, shadows, dark mode, product images.
- `references/motion.md`: any transition, animation, hover, press, gesture, tooltip, popover, accordion or theme switch.
- `references/motion-effects.md`: expressive motion for landing pages and brand moments, and the names of common effects.
- `references/ux-laws.md`: flows, forms, choices, navigation, onboarding, loading, empty and success states, charts.
- `references/audit.md`: audit mode. Uses `scripts/scan.py`, which lists code that likely breaks a rule.

## Before building

1. Find the design system: tokens, component library, fonts, icon set, animation library. Reuse it. Never hard-code a color, radius, shadow, duration or easing that a token already covers.
2. If there is none and you're starting a product UI, set one up first (anti-slop.md, "Start from a design system"): ask the user for one or two reference sites and their font and color preferences, or offer two or three directions to pick from. If you can't ask, choose deliberately and state the choice. Do not fall back to the AI defaults: cream background, Instrument Serif, indigo-violet gradients.
3. Add motion tokens if the project has none (motion.md, "Tokens").

## Defaults for every UI

These apply without opening a reference.

- One primary action per view in the project's primary button style. Everything else secondary or ghost (L4, C8).
- Group with spacing before borders, dividers or cards. One level of containment, never cards in cards (L2, S20).
- Inner radius = outer radius - padding (L1).
- Left-align text longer than two lines. Sentence case. Body text at regular weight. Headlines at about 1.1 line height with balanced wrapping (T1-T6).
- Tabular figures for numbers that change and for tables, right-aligned in columns (T8).
- Alpha borders, OKLCH colors, neutrals tinted toward the brand hue, readable secondary text (C1-C7).
- Touch targets of at least 44px, at least 24px in dense pointer UI. `dvh`, not `vh`, for full-height sections (L8, L15).
- Every data view has loading, empty and error states. Respond to every action within 400ms (U1, U2).
- Buttons say what they do. Headlines say what the product does. Labels sit above fields (U3, U4).
- Animations take 300ms or less, use ease-out to enter and exit, never start from scale 0, grow from their trigger and animate only transform and opacity. Nothing animates on keyboard navigation or all-day hover (M2-M8, M27).
- No decorative tells by default: italic accent words, eyebrows, pills above headlines, arrows on every button, sparkles, glows, three icon cards in a row (anti-slop.md).

## Self-review before finishing

1. Count the slop tells you added on each screen. Two or more: cut until at most one deliberate one remains.
2. Check every state: loading, empty, error, success, long text, missing data.
3. If you can run the app, look at it at a mobile and a desktop width, in light and dark mode, and use the motion: open and close menus and dialogs, press buttons, tab through with the keyboard.
4. Name the rule ids that shaped the result.
