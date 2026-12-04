---
name: ui-design
description: Frontend design guidelines for web UIs covering layout, typography, color, motion and UX laws, plus the tells that make a UI look AI-generated. Use when building, restyling, reviewing or animating the visual side of a web interface (pages, components, CSS, Tailwind, transitions), when choosing fonts, colors or a design system, and when asked to audit, polish or unslop an existing frontend.
---

# UI design

Guidelines and tips for interfaces that look designed rather than generated. They are recommendations, not requirements. The details and code live in `references/`. Each guideline has a stable id (S = anti-slop, L = layout, T = typography, C = color, M = motion, U = UX laws) that reviews and audit reports can cite.

Context decides. The project's design system, its established patterns and the user's choices come first. In an existing codebase, a pattern that goes against a guideline may be deliberate, or may not matter enough to change; match what is there when adding to it, and suggest changes to existing patterns only in audit mode. Apply a guideline where it makes the result better for the people using it.

Slop tells (anti-slop.md) are the exception to this flexibility. Don't add them without a stated reason, and don't copy them into new work because the existing UI has them. Tell the user about the ones you notice and leave in place.

## Pick the mode

- **Build:** new UI, or changes to existing UI. Go through "Before building", lean on the defaults below, open references whose trigger matches, and finish with the self-review.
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
- `references/audit.md`: audit mode. Uses `scripts/scan.py`, which lists code worth a second look.

## Before building

1. Find the design system: tokens, component library, fonts, icon set, animation library. Reuse it, and prefer its tokens to hard-coded colors, radii, shadows, durations and easings.
2. If there is none and you're starting a product UI, consider setting one up first (anti-slop.md, "Start from a design system"): ask the user for one or two reference sites and their font and color preferences, or offer two or three directions to pick from. If you can't ask, choose deliberately and state the choice rather than falling back to the usual AI defaults (cream background, Instrument Serif, indigo-violet gradients).
3. If the project has no motion tokens, adding a few helps keep animations consistent (motion.md, "Tokens").

## Good defaults

Reasonable starting points when the project doesn't say otherwise.

- One primary action per view in the project's primary button style, with the rest secondary or ghost (L4, C8).
- Group with spacing before reaching for borders, dividers or cards. One level of containment rather than cards in cards (L2, S20).
- Inner radius = outer radius - padding (L1).
- Left-align text longer than two lines. Sentence case. Body text at regular weight. Headlines at about 1.1 line height with balanced wrapping (T1-T6).
- Tabular figures for numbers that change and for tables, right-aligned in columns (T8).
- Alpha borders, OKLCH colors, neutrals tinted toward the brand hue, readable secondary text (C1-C7).
- Touch targets around 44px, at least 24px in dense pointer UI. `dvh` rather than `vh` for full-height sections (L8, L15).
- Data views with loading, empty and error states. Feedback on actions within about 400ms (U1, U2).
- Buttons that say what they do. Headlines that say what the product does. Labels above fields (U3, U4).
- Animations around 300ms or less, ease-out to enter and exit, starting near full size rather than scale 0, growing from their trigger, on transform and opacity. Little or no animation on keyboard navigation and all-day hover (M2-M8, M27).
- No decorative tells unless chosen on purpose: italic accent words, eyebrows, pills above headlines, arrows on every button, sparkles, glows, three icon cards in a row (anti-slop.md).

## Self-review before finishing

1. Count the slop tells on each screen you touched. Cut until at most one deliberate one remains, and report any you keep, with the reason.
2. Check the states: loading, empty, error, success, long text, missing data.
3. If you can run the app, look at it at a mobile and a desktop width, in light and dark mode, and use the motion: open and close menus and dialogs, press buttons, tab through with the keyboard.
4. Name the guideline ids that shaped the result. List anything flagged that you left as it is, with the reason.
