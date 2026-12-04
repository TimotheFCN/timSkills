# AI slop tells

Patterns that often make a UI read as AI-generated. Each one alone can be fine. A screen reads as slop when several stack up: the same cream page, italic accent word, eyebrow, pill, three icon cards and arrow buttons that every model produces.

## How to use this list

- **Building:** don't reach for any of these as a default. Use one only when it serves the brand and you can say why.
- **Reviewing:** count the tells per screen. Two or more is a reason to cut until at most one deliberate one remains. Cut the cheapest first: badges, eyebrows, arrows, italics, glows.
- A tell the project chose on purpose (a brand font, a brand cream) stays, when there is evidence of the choice: the design system, brand guidelines or the user. Being already in the code, or harmless on its own, doesn't make it deliberate. The problem is defaults, not the patterns themselves.
- Report every tell you keep, and why, so the user can decide.

The fix for most of this list is a real design system chosen before building. See "Start from a design system" at the end.

## Contents

- Type and copy: S1-S9
- Decoration: S10-S18
- Surfaces and imagery: S19-S23
- Structure and behavior: S24-S26

## Type and copy

**S1. One italic word in the headline.** "Small studio. *Wide-open* thinking." Often a serif italic in the accent color, inside a sans headline. Set the headline in one style. If a word needs weight, earn it with the wording.

**S2. Instrument Serif and look-alike display serifs.** Condensed, high-contrast serif headlines are the go-to AI serif. Choose display fonts for the brand. If you choose a serif, choose it on purpose and pair it.

**S3. Over-tight tracking on display type.** Heavy condensed caps with negative letter-spacing until letters touch. Keep default tracking. Large sans headings can take a slight negative value (around -0.01em to -0.02em). Letters shouldn't collide.

**S4. Eyebrows and label clutter.** A tiny uppercase, letter-spaced, often mono label above every section ("—— THE GAP", "INTERPRETABILITY RESEARCH LAB", "// data products"), and letter-spaced ALL CAPS taglines ("SPECIALTY COFFEE. EVERYDAY MAGIC."). The most frequent tell. Delete eyebrows that repeat the heading ("FAQ" above "Questions, answered"). Write subtitles in sentence case.

**S5. Mono fonts outside code.** Mono pills, mono headline words with a block cursor, mono stat labels, mono tags. Use mono only for code, commands, IDs, hashes and other literal data.

**S6. Two-word sentences and periods in titles.** "One gateway. Every agent." "Diff-first, always." "Plans first. Acts second." Write a headline that says what the product does, with no trailing period on headings and labels.

**S7. Filler words.** "Quiet" (Claude's favorite), "real" (every model's), and vague headlines like "Curiosity, meet clarity." Replace with the concrete claim: "Cited answers from papers."

**S8. Made-up stats.** "99.99% uptime", "12B+ agent steps", counting up in mono. Never invent numbers. Show a real number with its source, or show nothing.

**S9. Verbose, redundant copy.** Founder-story paragraphs, a subtitle that repeats the title, three sentences where one works. Cut to what the reader needs to act.

## Decoration

**S10. Pills and tags.** A "New" or "v2.4 · parallel sub-agents are here →" pill above the headline, "Backed by YC" chips, and rows of outlined uppercase tags under every item. Delete them unless the news is real, current and matters to this reader.

**S11. Arrows on every button.** Claude appends "→", GPT appends "↗". Use an arrow only where it means something: "↗" for an external link, "→" for moving forward in a flow. A plain verb label is the default.

**S12. Interpuncts between words.** "macOS · Linux · Windows · MIT licensed". Use layout gap, commas or a real list.

**S13. Sparkle icons.** "✨" on a sign-up button that has nothing to do with AI. Reserve sparkles for actual AI actions, if at all.

**S14. Pulsing green dots.** "● LIVE", "48/48 NOMINAL" status pills on pages with nothing live. Show status only when it is real and the user needs it.

**S15. Icon tiles and three icon cards in a row.** An icon in a tinted rounded-square tile on every card, three equal bordered cards in a row. Among the most common tells. Give the most important feature more space (L5), show the product (L13), or use a plain list.

**S16. Numbered sections.** "01", "02" serif numerals or "i.", "ii.", "iii." over cards that are not a sequence. Number only real steps.

**S17. Colored left-border callouts.** A thin accent bar on the left of quotes and cards. Claude's callout look. Use spacing, type size or a quote mark instead.

**S18. Glows, gradients and embellishments.** Blurry radial glows behind the hero ("light with no source"), indigo-to-violet gradient banners, purple-to-pink gradient buttons and text, neon glowing borders on the "Most popular" card. Remove them. Emphasis comes from layout and one accent color (C8).

## Surfaces and imagery

**S19. Cream backgrounds.** Warm off-white, often `#F4F1EA`, as the default page color. Choose the background as part of the palette. White or a neutral tinted toward the brand hue (C5) are both fine when chosen.

**S20. Boxes everywhere.** Everything in a card, cards inside cards (Gemini's favorite), bordered containers with inner dividers, a hairline between every row. Group with spacing (L2) and keep one level of containment.

**S21. Decorative visuals instead of the product.** Dithered or halftone images, ASCII-art globes, glossy 3D spheres, constellation line art. Show the actual product UI (L13).

**S22. Over-detailed UI and diagrams.** Micro-badges, live tickers, "Synced" statuses, sub-metrics under every number, architecture diagrams with chips and status dots on every node. Show the few things that matter and let the rest go (U11).

**S23. Shades of one ink for emphasis.** A paragraph whose middle sentence drops to pale gray, several opacities of the same text color on one screen. Keep two or three text colors and make the quiet one still readable (C7).

## Structure and behavior

**S24. Every section slides up and fades in on scroll.** Same reveal, every section. Content is visible by default. Animate only where motion explains something (M1).

**S25. Emoji as icons and mixed icon sets.** Use one icon set, with strokes matched to the text beside them (T18). No emoji as UI icons.

**S26. Controls with no shared system.** Buttons in one toolbar with different heights, fills and tints. Use one button scale: same height and radius per size, one primary style, one secondary, one ghost (U14).

## Start from a design system

AI output converges on the same look because it has no taste input. Give it one before building.

1. **Reference.** Get one or two sites or screenshots the user likes and match or combine their styling. Ask the user for them when starting a new product UI.
2. **Fonts and colors chosen by the user.** Offer two or three directions (font pairing and an OKLCH palette with one accent), let the user pick or mix, and record the choice as tokens.
3. **Build from tokens.** Colors, fonts, radii, shadows, durations and easings come from the tokens. A value that isn't a token is worth a second look.
