# Color, surfaces and images

Further reading: Dan Liu's tips on choosing colors.

## Contents

- Palettes: C1-C3
- Neutrals, borders and text: C4-C8
- Dark mode: C9-C10
- Depth and images: C11-C13

## Palettes

**C1. Build palettes in OKLCH.** HSL lightness isn't perceptual: at `hsl(h 90% 50%)` yellow looks light and blue looks dark. In OKLCH equal L looks equally bright, so a set of category colors at the same L reads as one family.

```css
--swatch: oklch(76% var(--c) var(--h));  /* same perceived lightness for every hue */
```

Tailwind v4's default palette is already OKLCH.

**C2. One hue per color scale.** Every shade of "blue" keeps the same hue and changes lightness (and chroma). Before: shades at hue 196 and 252, which read as cyan and lavender. After: all at hue 222. A slight hue shift toward lighter shades can be deliberate.

**C3. Gradients interpolate in OKLCH.** A blue-to-amber gradient in sRGB goes muddy gray in the middle (`#8d807b`); in OKLCH it stays vivid (`#df57a9`).

```css
background: linear-gradient(90deg in oklch, #2563eb, #f59e0b);
```

Tailwind v4 interpolates in oklab by default; `bg-linear-to-r/oklch` picks OKLCH. Use gradients for a reason (data, product imagery, brand), not as decoration (S18).

## Neutrals, borders and text

**C4. Alpha borders.** A solid hex border (`#e4e4e7`) looks pasted on over colored or image backgrounds. A translucent border darkens whatever is behind it and looks right everywhere.

```css
border-color: rgb(0 0 0 / 0.12);          /* light UI */
border-color: rgb(255 255 255 / 0.1);     /* dark UI */
```

**C5. Tint the neutrals.** Pure gray looks dull. Tint grays slightly toward a hue: the brand hue, or a cool blue when there is no reason to pick another (`--gray-100: #f4f4f4` becomes `#e8eef9`). In OKLCH: chroma around 0.005-0.02 at the chosen hue.

**C6. Tint text on colored backgrounds.** Black text on a pale amber banner looks harsh. Use a dark shade of the background's hue for text and icons (`#92400e` on amber-100).

**C7. Readable secondary text, few text colors.** De-emphasized text is still readable (WCAG AA, 4.5:1 for body text). Use two or three text colors (primary, secondary, maybe tertiary), not a different opacity per sentence (S23).

**C8. One accent color.** One saturated brand color marks the primary action and key highlights, and everything else stays neutral, so the accent means "act here". A new UI with no primary style yet gets its primary button in the accent. A brand that is deliberately black and white keeps its black primary.

## Dark mode

**C9. Show depth with lighter surfaces.** Shadows barely show on dark backgrounds. Each raised layer is lighter: page around OKLCH L 15%, cards 22%, popovers and menus 30% (about `#0b0b0d`, `#1b1b20`, `#2d2d33`). Same color for every layer flattens the UI.

**C10. Mute brand colors.** Saturated brand colors glare on dark backgrounds. Raise lightness and lower chroma for dark mode (`#0000ff` becomes `#8ab4f8`), and do the same for status greens and reds.

## Depth and images

**C11. Layer small shadows.** One big blurry shadow looks fake. Stack two or three small ones: a tight contact shadow and a soft short ambient one. Starting point:

```css
box-shadow:
  0 0 0 1px rgb(0 0 0 / 0.04),
  0 1px 2px rgb(0 0 0 / 0.06),
  0 4px 12px rgb(0 0 0 / 0.06);
```

**C12. Fade scroller edges with a mask.** A horizontal carousel hard-clipped at the panel edge looks sliced. Fade the outer 15% on each side; this works on any background.

```css
.scroller { mask-image: linear-gradient(90deg, transparent, black 15% 85%, transparent); }
```

**C13. Multiply product shots on light surfaces.** Product photos on white backgrounds show as white boxes on a tinted card. `mix-blend-mode: multiply` (`mix-blend-multiply`) makes the white take the card color. Only on light surfaces; in dark mode use cut-out images instead.
