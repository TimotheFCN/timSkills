# Layout, spacing and components

## Contents

- Shape and grouping: L1-L3
- Emphasis: L4-L6
- Sizing and spacing: L7-L11
- Alignment and content: L12-L15

## Shape and grouping

**L1. Concentric radius.** A rounded element inside a rounded element gets `inner radius = outer radius - padding`. Equal radii make the gap thicker at the corners than on the sides.

```css
.card  { border-radius: 48px; padding: 18px; }
.media { border-radius: calc(48px - 18px); } /* 30px */
```

With tokens: `border-radius: calc(var(--radius-card) - var(--space-card))`. Clamp at 0 when padding exceeds the radius.

**L2. Group with spacing, not boxes.** Related items sit close, unrelated groups sit further apart (law of proximity). A form with Name, Email, Phone and then Street, City, ZIP reads as two groups from spacing alone, with no headings or boxes. Before adding a border, divider or card, try a larger gap between groups. Remove borders and dividers that only repeat what spacing already shows.

**L3. Shared background for related controls.** When spacing alone can't group controls, put them on one subtle shared surface (law of common region). A toolbar with B, I, U, S and three alignment buttons becomes two light-gray rounded groups with a gap between. Use one level of containment, never cards in cards.

## Emphasis

**L4. One primary action per view.** One button carries the primary style (filled, and the accent color when the system has one). Every other action is secondary (outlined or neutral) or ghost. Two "Start trial" buttons with equal weight compete; make the one you want chosen the only filled one.

**L5. Make the important thing different.** Equal weight everywhere means nothing stands out.
- Recommended plan: the one card with a filled accent background, slightly larger, stronger shadow (Von Restorff effect).
- Main feature: give it the large cell of an asymmetric layout, with the others stacked small beside it, instead of three equal columns.

**L6. Keep destructive actions away from the primary one.** In a dialog footer, Delete goes to the far left and Cancel and Save stay together on the right.

```css
.footer { display: flex; gap: 8px; }
.footer .delete { margin-right: auto; }
```

## Sizing and spacing

**L7. Button and pill proportions.** The label's text is about half the button's height. Over-tall buttons (24px vertical padding) look bloated; `padding: 10px 20px` fits a 14-16px label. Horizontal padding is about twice the vertical on buttons, toasts, pills and chips (`padding: 12px 24px`, not `12px` all round).

**L8. Hit areas of at least 44px for touch.** A 24px icon button gets a 44 x 44px hit area on touch layouts. Dense pointer UI (desktop toolbars, table rows) keeps at least 24px. Enlarge the hit area without changing the visuals:

```css
.icon-button { position: relative; }
.icon-button::before {
  content: ""; position: absolute;
  inset: 50% auto auto 50%; translate: -50% -50%;
  width: max(100%, 44px); height: max(100%, 44px);
}
```

Keep neighboring hit areas from overlapping.

**L9. Frequent targets are big and close (Fitts's law).** Put the primary or frequent action near where the pointer or thumb already is, and make it large. A tiny "×" in the far corner is slower than a large "Close" button near the content.

**L10. More space above headings than below.** A heading belongs to the content after it. `h2 { margin: 48px 0 8px; }` instead of equal margins that leave it floating between sections.

**L11. Stacked text gap equals the smaller text's height.** A big number and its label ("12,480" over "Visitors this week") get a gap about the label's text height, not zero and not a random large value.

## Alignment and content

**L12. Align by eye, not by pixels.** Geometric centering can look wrong. A play triangle centered in its circle looks shifted left; nudge it right until it looks centered. The same applies to icons with uneven visual weight and to round shapes next to square ones.

**L13. Show the actual product.** A hero with an abstract 3D sphere or floating chips tells nothing. Replace it with a real screen of the product doing its job: the question, the answer, the citations.

**L14. Landing page CTAs bigger than feels normal.** On marketing pages the main CTA is much larger than app buttons (font-size 34px rather than 20px). App UI keeps normal button sizes.

**L15. Full-height sections use dynamic viewport units.** `100vh` on mobile Safari runs under the browser toolbar and hides the bottom of the hero, CTA included. Use `100dvh` (`h-dvh`, `min-h-dvh` in Tailwind), or `100svh` when the height must not change while the toolbar collapses.
