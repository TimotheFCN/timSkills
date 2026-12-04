# Audit and fix an existing frontend

The goal is to bring an existing UI closer to these guidelines where users benefit. It is not a rewrite and not a rebrand. The guidelines are suggestions: the project's context decides which ones are worth applying, and some patterns that go against them are deliberate or don't matter.

Copy this checklist into your notes and tick it off:

```
- [ ] 1. Map the stack and the design system
- [ ] 2. Run the scanner
- [ ] 3. Review the main screens
- [ ] 4. Triage into a fix plan
- [ ] 5. Fix in batches: tokens, then shared components, then screens
- [ ] 6. Verify each batch
- [ ] 7. Report
```

## 1. Map the stack and the design system

Find, before judging anything:
- Framework and styling: Tailwind and its major version, CSS modules, CSS-in-JS. Where the tokens live (`@theme`, `:root` variables, `tailwind.config`).
- Component library: shadcn/ui (copied into the repo, edit it there), Radix, Base UI, MUI, Headless UI, or custom.
- Animation: CSS, Motion, GSAP. Dark mode mechanism (class, `data-theme`, `next-themes`). Fonts.
- The shared primitives: Button, Input, Dialog, Popover, DropdownMenu, Tooltip, Toast, Tabs, Card, Table. Most findings get fixed once, there.

## 2. Run the scanner

```sh
python3 <this skill's folder>/scripts/scan.py src
python3 <this skill's folder>/scripts/scan.py src --only M3,M5,M7 --all
```

It prints leads grouped by guideline id and finding, capped at 12 per finding unless `--all`. A lead is not a verdict: open each one and judge it in context. Hits in tokens and shared primitives matter most. Hits in a rare marketing moment, or a choice the brand made on purpose, are usually fine.

The scanner can't see behavior. Check these by hand in step 3: keyboard navigation that animates (M2), tooltip skip delay (M12), popover origin (M8), drag and release (M20-M22), crossfades showing two icons (M18), bold text shifting layout (T9), placeholder-only fields (U4), missing loading, empty and error states (U2).

## 3. Review the main screens

If you can run the app, open the main screens at desktop and mobile widths, in light and dark mode: the core flow, a form, a list or table, a dialog, and the landing page if there is one. Interact with menus, dialogs, tooltips, buttons, keyboard navigation and the theme switch. If you can't run it, read the components that render those screens.

For each screen:
- Count the slop tells (anti-slop.md).
- Hierarchy: one primary action, grouping by spacing, heading spacing, alignment (layout.md, typography.md).
- Color: tokens, borders, text contrast, dark mode surfaces (color.md).
- States, forms and flows (ux-laws.md).
- Motion: timing, easing, origin, frequency (motion.md).

## 4. Triage into a fix plan

Write each finding as: guideline id, location, problem, fix, impact. Order them:

1. **Broken or hard to use:** small hit areas, `100vh` hiding a CTA, placeholder-only labels, missing states, unreadable text, layout shift, keyboard lag, stuck hover on touch.
2. **System-level fixes:** easing and duration tokens, press feedback in Button, origin and start scale in Popover and DropdownMenu, tooltip delays, alpha borders, tabular figures. One change fixes every screen.
3. **Screen-level polish:** spacing and grouping, alignment, button labels, empty states.
4. **Slop cleanup:** glows, eyebrows, pills, arrows, italic accent words, decorative visuals.

Apply clear, local fixes from all four groups directly. Ask before changing brand fonts, colors or backgrounds, rewriting marketing copy, removing sections, or changing behavior users rely on. Propose those as a short list of before and after options.

Leave a finding unfixed only for one of these reasons, and name it:
- **Deliberate:** there is evidence the project chose it. The design system or brand guidelines define it, the user asked for it, or it is applied consistently as part of the product's identity. Being already in the code is not evidence.
- **False positive:** the code doesn't do what the scanner lead suggests.
- **Needs the user:** it falls under the ask list above.
- **Not worth it:** the fix costs much more than it gives, such as a large refactor for a small polish gain. This reason doesn't apply to slop tells (S ids). They shape how the whole product is perceived and most are cheap to remove.

Slop tells get a stricter bar: keep one only when it is deliberate. "It doesn't hurt on its own" is not a reason, because the tells read as slop when they stack. Where several deliberate ones meet on one screen, check whether together they still read as generated, and raise it with the user if they do.

## 5. Fix in batches

Order: tokens, then shared components, then individual screens. One theme per batch ("motion tokens, press feedback and popover origin"). Reuse the project's existing tokens and utilities and follow its conventions. Keep each diff small enough to review.

Library notes:
- shadcn/ui: check whether the menu and popover content in the repo already starts at `zoom-in-95` and uses the Radix origin variable (M7, M8). Check the TooltipProvider's `delayDuration` (M12).
- Tailwind v3: `future: { hoverOnlyWhenSupported: true }` fixes touch hover in one line (M29).
- Motion: one `<MotionConfig reducedMotion="user">` at the root covers M31.

## 6. Verify each batch

Run the project's typecheck, lint and tests. Then look: before and after screenshots of the affected screens where you can take them, the interaction itself for motion changes, a mobile width and dark mode. Rerun the scanner with `--only` on the ids the batch addressed.

## 7. Report

List:
- The changes, grouped by guideline id, with their locations.
- The decisions that need the user, with options.
- Every flagged item you left unfixed, with its id, location and reason from step 4. This includes scanner leads dismissed as false positives, grouped by id. Nothing flagged is dropped silently.
