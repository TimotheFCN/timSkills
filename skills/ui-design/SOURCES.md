# Sources

Maintainer notes. `SKILL.md` doesn't link this file, so agents never load it.

The rules come from 13 Instagram reels by charles.unemployed (November 2026). Each reel was transcribed, its caption read, and its on-screen demos (before and after panels, code labels, timings) extracted frame by frame. The ids say where each reel's content ended up.

| Reel | Title on screen | Rules |
| --- | --- | --- |
| [DgQVS1SR235](https://www.instagram.com/p/DgQVS1SR235/) | 20 Practical Animation Tips | M2, M3, M5, M7-M9, M11, M12, M15, M18, M19, M23, M28, M29, L8 |
| [Df2jIVJxcTM](https://www.instagram.com/p/Df2jIVJxcTM/) | 10 Niche Animation Hacks | Motion tokens, M7, M10, M12, M13, M15, M17, M21, M22, M27, M30 |
| [DfXKRDQRBS_](https://www.instagram.com/p/DfXKRDQRBS_/) | 20 Ways to Make Beautiful AI Animations | M3-M9, M11, M14-M16, M18, M20, M22-M24, M26 |
| [DfphRvFBx54](https://www.instagram.com/p/DfphRvFBx54/) | 20 Principles of UX & Animation | M1-M3, M5, M16, M17, M23-M25, L8, L9, U1, U5, U6, U12, U15 |
| [DgYO7KYRrdQ](https://www.instagram.com/p/DgYO7KYRrdQ/) | 20 Motion Design Effects You Should Know | motion-effects.md |
| [DgDL0qsR_uD](https://www.instagram.com/p/DgDL0qsR_uD/) | 20 Design Laws to Give Claude | L2, L3, L5, U7-U11, U13, U14, U16-U23 |
| [DfxOhZmyLXz](https://www.instagram.com/p/DfxOhZmyLXz/) | 10 Niche Design Hacks | L1, L15, C1, C3, C4, C9, C12, C13, T18, M18 |
| [Dfzq7tSSEER](https://www.instagram.com/p/Dfzq7tSSEER/) | 10 Niche Typography Hacks | T4, T9-T17 |
| [DgIYTG0xNrM](https://www.instagram.com/p/DgIYTG0xNrM/) | 20 Practical Design Tips | T1-T3, T6-T8, L6, L7, L10, L11, L14, C2, C5, C6, C10, C11, U2-U4 |
| [DfcnAJFhAa1](https://www.instagram.com/p/DfcnAJFhAa1/) | 20 Ways to Unslop AI Designs | L1, L2, L4, L5, L12, L13, T5, T8, C7, C8, S10, S1, S5, S7, S18, S20, S21, S25, S26, U2 |
| [DfSbDWhR2bi](https://www.instagram.com/p/DfSbDWhR2bi/) | 20 AI Design Slop Indicators | anti-slop.md, and its "Start from a design system" process (from the caption) |
| [Df4_p_ZEYB9](https://www.instagram.com/p/Df4_p_ZEYB9/) | 20 signs your design is AI slop | Same recording as DfSbDWhR2bi, re-edited |
| [DgF9OjDxYKD](https://www.instagram.com/p/DgF9OjDxYKD/) | 20 AI Design Slop Indicators (second list) | anti-slop.md, the model attributions, and the "one alone is fine, stacking is slop" rule (from the caption) |

Credits named in the captions: Dan Liu's "10 practical tips for improving your text layout" and "10 practical tips for choosing colors" threads and Emil Kowalski (DgIYTG0xNrM), Raphael Salaja's userinterface.wiki, Disney's "The Illusion of Life", Jon Yablonski's "Laws of UX" and Emil Kowalski's frequency-of-use rule (DfphRvFBx54), Shohei Ohtaki (DgYO7KYRrdQ).

## Decisions made while merging

- Entrance scale: one reel says 0.95, another 0.97. M7 uses 0.97 for dialogs and 0.95 for popovers and menus.
- Overshoot appears as a recommended effect (motion-effects.md) and as something to avoid (M6). M6 keeps it out of everyday UI and allows it on rare, playful moments, following the frequency-of-use rule.
- The prevalence figures ("on 93% of AI pages") and model attributions are the creator's own, without a cited source.
- Added beyond the reels: M31 (reduced motion), the grid fallback in M13, the Tailwind, Radix and Base UI specifics, the layered shadow values in C11, and the version notes. Everything else traces to a reel.
