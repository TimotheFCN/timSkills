# Named motion effects

A vocabulary for expressive motion on landing pages, brand moments and rewards. Use the name when discussing a design, and pick an effect for the job in the "Good for" column. In productive app UI, motion.md suggests keeping most of these out (M1, M2, M6): in app UI, bouncy effects such as pop-in and overshoot stay subtle and limited to rare or playful moments. Under reduced motion (M31), drop zoom-through, parallax, shakes and glitches. Keep glitches under three flashes per second. Further reading: Shohei Ohtaki's motion work.

| Effect | What it is | Good for | How |
| --- | --- | --- | --- |
| Zoom through | The camera dives into something and out the other side | Intros | Scale a layer up past the viewport while the next scene scales in from small; WebGL or CSS 3D for depth |
| Pop-in | Scales up from small with a slight overshoot, then settles | New messages, notifications, small icons | Spring with a little bounce; stagger groups by about 40ms |
| Liquid transition | Liquid floods in and becomes the next scene | Switching products or variants | Animated SVG path or blob mask in the next item's color |
| Count-up | A number runs up fast and eases onto its final value | Stats | Animate from a lower value with ease-out; tabular figures (T8) |
| Particles | Many small pieces scatter, often reacting to the cursor | Hero backgrounds | Canvas or WebGL; keep it behind content and cheap |
| Mask transition | The next scene opens inside a growing shape | Opening a project or case study | Animate `clip-path: circle()` from the thumbnail to full screen |
| Kinetic typography | The letters themselves move, flip or swap for shapes | Big headlines | Split into characters and stagger transforms (GSAP SplitText, Motion) |
| Shape morph | One shape melts into another | Icon swaps (play and pause, menu and close) | Interpolate SVG paths with matching point counts (flubber, GSAP MorphSVG) |
| Parallax | Near layers move faster than far ones | Faking depth in illustrated heroes | Translate layers at different rates on scroll or pointer move |
| Glitch | The image breaks into offset slices with RGB split for a moment | Edgy or tech brands | Short keyframes on `clip-path` slices and colored offset copies |
| Burst | Lines and dots shoot out as something appears | Rewarding a tap (like, favorite) | A few absolutely positioned particles flying out and fading within about 500ms |
| Shape transition | Shapes sweep across and uncover the next page | Hiding a page load | Bands in the destination's colors covering the route change, then sweeping off |
| Typewriter | Text appears one character at a time | AI chat replies, animated prompt placeholders | Reveal characters on an interval; stream real tokens when there are some |
| Motion trail | Fading copies follow a moving object | Making a fly-to-cart feel fast | Several delayed, fading clones on the same path (M23) |
| Flip | Turns over like a card to show its back | Two faces in one footprint: bios, product details | `rotateY` with perspective (M25) |
| Liquid motion | Blobs stretch and merge like drops of water | Hover effects | SVG gooey filter (blur plus contrast) or metaball shader following the pointer |
| Line draw | A line draws itself on | Charts, routes, signatures | Animate `stroke-dashoffset` from the path length to 0 |
| Overshoot | Goes slightly past the target, then settles back | Toggles and segmented controls that should feel less robotic | Spring with small bounce; marketing and playful UI only (M6) |
| Light sweep | A band of light glides across a surface | Premium objects: cards, badges, a hero CTA | Animated linear-gradient highlight, masked to the shape |
| Impact shake | The frame shakes when something lands | Giving a landing weight: a "Paid" stamp | The stamp scales down from about 2x onto the surface, then the container shakes for 100-200ms |

The twelve animation principles from Disney's "The Illusion of Life" apply to UI too: squash and stretch, anticipation, follow-through and arcs are in M23-M24, slow in and slow out in M5, staging in M1, snappy timing in M3.
