# Typography

## Contents

- Hierarchy and rhythm: T1-T8
- Layout stability: T9-T12
- Text details: T13-T17
- Icons next to text: T18

Tailwind equivalents are in parentheses. Further reading: Dan Liu's tips on text layout.

## Hierarchy and rhythm

**T1. Left-align long text.** Centered paragraphs give every line a different start, so the eye hunts. Center only short text (one or two lines: hero subtitle, empty state). Everything longer is left-aligned, heading included when it sits above a left-aligned paragraph.

**T2. Body text is regular weight.** If everything is bold, nothing stands out. Body at 400, bold (600-700) for titles and labels only.

**T3. Tight headline line height.** Headlines around `line-height: 1.1` (1.0-1.2 depending on the face), body around 1.5. A 1.5 headline leaves gaps between its lines.

**T4. Fluid headline size.** Scale with the viewport instead of jumping at breakpoints.

```css
h1 { font-size: clamp(2rem, 1rem + 5vw, 4rem); }
```

**T5. Balanced headline wrapping.** No orphan word alone on the last line of a headline. `text-wrap: balance` on headings (`text-balance`) and `text-wrap: pretty` on paragraphs (`text-pretty`).

**T6. Sentence case.** Labels, buttons, headings, menu items and settings: "Email notifications", "Save changes". Not Title Case and not ALL CAPS.

**T7. Align mixed sizes on the baseline.** "$24" next to "/ month" shares a baseline, not a vertical center. `align-items: baseline` (`items-baseline`).

**T8. Numbers.** Numbers that change (counters, timers, prices, live values) and numbers in tables use tabular figures so the width doesn't jitter: `font-variant-numeric: tabular-nums` (`tabular-nums`). Right-align numeric table columns so digits and decimals line up.

## Layout stability

**T9. Reserve the bold width.** A tab or nav item that turns bold when selected gets wider and shifts its neighbors. Reserve the bold width with a hidden bold copy in the same grid cell.

```css
.tab { display: inline-grid; }
.tab > *, .tab::after { grid-area: 1 / 1; }
.tab::after { content: attr(data-text); font-weight: 700; visibility: hidden; }
```

```html
<button class="tab" data-text="Analytics"><span>Analytics</span></button>
```

**T10. Trim text boxes on short labels.** Fonts reserve space for descenders, so all-caps or short labels sit slightly high in buttons and badges. Trim the box to cap height and baseline. Where unsupported it is ignored, so it is safe to add. Trimming changes the box height in supporting browsers only, so give such buttons an explicit height.

```css
.button-label { text-box: trim-both cap alphabetic; }
/* longhand: text-box-trim: trim-both; text-box-edge: cap alphabetic; */
```

**T11. Underline offset.** Default underlines cut through g, y and p. `a { text-underline-offset: 0.2em; }` (`underline-offset-[0.2em]`).

**T12. Superscripts that don't push lines apart.** A `<sup>` makes its line taller and the paragraph's rhythm uneven.

```css
sup { line-height: 0; position: relative; vertical-align: baseline; top: -0.5em; }
```

## Text details

**T13. Small caps for acronyms in running text.** "CRM", "REST API", "PDF" in full caps shout inside a sentence. `abbr { font-variant-caps: all-small-caps; }`. Only when the font has real small caps; synthesized ones look thin, so check first.

**T14. Curly quotes and apostrophes.** Copy reads better with “ ” and ’ (It’s, don’t) than with straight `"` and `'`. This is a text change, not CSS. In JSX write the characters directly, which also avoids `react/no-unescaped-entities`. Code, attributes and CSV stay straight.

**T15. Truncate file names in the middle.** End truncation hides the extension, so "Q4 board update final ve…" twice tells nothing. Split the name and keep the extension.

```css
.file { display: flex; min-width: 0; }
.file .name { overflow: hidden; text-overflow: ellipsis; white-space: nowrap; }
.file .ext  { flex-shrink: 0; }
```

```html
<span class="file"><span class="name">Q4 board update final</span><span class="ext">.pdf</span></span>
```

**T16. Clamp titles in card grids.** Titles that wrap to 2, 3 and 4 lines give cards different heights. Clamp to two lines (`line-clamp-2`) and expose the full title with a `title` attribute or tooltip.

```css
h3 { display: -webkit-box; -webkit-box-orient: vertical; -webkit-line-clamp: 2; overflow: hidden; }
```

**T17. Hyphenate narrow columns.** Narrow columns, especially justified ones, open rivers of white between words. Avoid justified text in narrow columns. Where narrow text remains, `hyphens: auto` (`hyphens-auto`) with a `lang` attribute on `<html>`, without which browsers don't hyphenate.

## Icons next to text

**T18. Match icon stroke to text weight.** Hairline icons beside bold labels look unfinished. Raise the icon's stroke width until it matches the text's stem thickness (from 1 to about 2.5 next to bold labels). Use one icon set with one stroke weight per context. Lucide and similar sets take a `strokeWidth` prop.
