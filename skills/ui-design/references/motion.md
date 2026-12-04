# Motion

Guidelines for UI animation: transitions, feedback, gestures. The durations and curves are starting points to tune by eye, not exact requirements. Code uses CSS, Tailwind and Motion (`motion/react`, formerly Framer Motion). Translate to the project's animation library. Further reading: Emil Kowalski's writing on animation (M2 follows his frequency-of-use idea) and Raphael Salaja's userinterface.wiki.

## Contents

- Whether to animate: M1-M2
- Timing and easing: M3-M6 (tokens below)
- Enter, exit and swap: M7-M14
- Feedback: M15-M19
- Gestures: M20-M22
- Physical motion: M23-M26
- Performance and robustness: M27-M31

## Tokens

Good starting values if the project has no easing tokens of its own.

```css
:root {
  --ease-out: cubic-bezier(0.32, 0.72, 0, 1);            /* enter and exit: dialogs, sheets, toasts */
  --ease-in-out: cubic-bezier(0.645, 0.045, 0.355, 1);   /* moving on screen (easeInOutCubic) */
  --ease-in-out-strong: cubic-bezier(0.77, 0, 0.175, 1); /* steppers, accordions (easeInOutQuart) */
}
```

In Tailwind v4, defining `--ease-out` and `--ease-in-out` in `@theme` makes the `ease-out` and `ease-in-out` utilities use these curves. In Motion, pass the arrays: `ease: [0.32, 0.72, 0, 1]`.

| Interaction | Duration | Easing |
| --- | --- | --- |
| Button press | 150ms | ease-out |
| Tooltip, hover card | 150ms, instant after the first (M12) | ease-out |
| Dropdown, select, popover | 150-250ms, about 180-200ms | ease-out |
| Dialog, accordion | 250ms | ease-out; accordion strong ease-in-out |
| Toast, element moving on screen | 300ms | ease-out to enter, ease-in-out to move |
| Full-panel slide (stepper, tab content) | up to 350ms | strong ease-in-out |
| Exit | about 20% shorter than its entrance | ease-out |
| Keyboard navigation, all-day hover | none | none |

## Whether to animate

**M1. Animate with a purpose.** Motion should give feedback (press, success, error), orient (where something came from or went), keep continuity (the same object changing state), or mark a rare moment. Decoration that plays on every visit is usually worth cutting (S24). Direct the eye to one thing at a time: when a card opens, it comes forward and the rest dims or recedes.

**M2. The more often it's used, the less it animates.**
- Anything driven by the keyboard (arrow keys through a command palette or list, shortcuts) is best without a transition. A 200ms highlight slide lags behind fast key presses. `transition: none`.
- Hover on lists people use all day (inbox rows, tables, menus) is instant.
- Things seen once (onboarding, a success screen, a landing page) can carry more motion.

## Timing and easing

**M3. Keep UI animations around 300ms or less.** A 180ms select feels faster than a 400ms one. Use the table above. Only full-panel slides go up to 350ms. Longer durations are for marketing moments.

**M4. Exits are shorter than entrances.** About 20% shorter: 250ms in, 200ms out. The user already decided to dismiss.

**M5. Pick easing by what the motion does.**
- Entering or leaving: ease-out. It responds at once and settles gently. Avoid ease-in here: at the same 300ms it feels slower because nothing happens at first.
- Moving from one place to another on screen: ease-in-out, like a car accelerating and braking.
- Avoid `linear` for movement. Linear is for progress bars, spinners and continuous loops.
- Prefer the custom curves in the tokens to CSS's built-in keywords, which are weak.

**M6. Little or no bounce on everyday UI.** Menus, dialogs, panels and lists settle without overshoot. Springs use `bounce: 0`. Save overshoot and bounce for rare, playful moments (a like, a reward, a pricing toggle on a marketing page), not for what people use all day.

## Enter, exit and swap

**M7. Avoid animating from scale 0.** Something growing from a point looks like it comes from nowhere. Start near full size and fade in.

```css
@keyframes enter { from { opacity: 0; scale: 0.97; } }
.dialog  { animation: enter 250ms var(--ease-out); }
.popover { animation: enter 200ms var(--ease-out); } /* popovers and menus can start at 0.95 */
```

Small icons swapping in place are the exception (M18).

**M8. Grow from the trigger, shrink back into it.** Popovers, dropdowns and menus set `transform-origin` to the side or corner nearest their trigger, and exit toward it. Not `center`. Headless libraries expose the origin as a CSS variable:

- Radix: `--radix-popover-content-transform-origin`, `--radix-dropdown-menu-content-transform-origin`, `--radix-tooltip-content-transform-origin`, and the same pattern for select, hover card and context menu.
- Base UI: `--transform-origin`.

```css
.popover { transform-origin: var(--radix-popover-content-transform-origin); }
```

Tailwind v4: `origin-(--radix-popover-content-transform-origin)`. Tailwind v3: `origin-[var(--radix-popover-content-transform-origin)]`.

Modals that are centered on screen keep a centered origin.

**M9. Overlap the old and new state.** No blank beat between them. "Save" slides up and fades out while "Saved" slides in from below, both visible for about 100ms. When one element replaces another in the same spot, take the outgoing one out of layout so the new one sits in place at once:

```jsx
<AnimatePresence mode="popLayout" initial={false}>
  <motion.span
    key={state}
    initial={{ opacity: 0, y: 8 }}
    animate={{ opacity: 1, y: 0 }}
    exit={{ opacity: 0, y: -8 }}
    transition={{ duration: 0.2, ease: [0.32, 0.72, 0, 1] }}
  />
</AnimatePresence>
```

`mode="sync"` (the default) lets both occupy layout and the new one jumps when the old leaves. `mode="wait"` adds the blank beat.

**M10. Slide in the direction of travel.** Steppers, wizards, tabbed content and carousels slide: Next moves the current step out left and the next in from the right; Back reverses it. A crossfade loses the sense of direction.

```jsx
const slide = {
  enter: (dir) => ({ x: dir > 0 ? "100%" : "-100%" }),
  center: { x: 0 },
  exit: (dir) => ({ x: dir > 0 ? "-100%" : "100%" }),
};

<div style={{ overflow: "hidden" }}>
  <AnimatePresence initial={false} custom={direction} mode="popLayout">
    <motion.div
      key={step}
      custom={direction}
      variants={slide}
      initial="enter"
      animate="center"
      exit="exit"
      transition={{ duration: 0.35, ease: [0.77, 0, 0.175, 1] }}
    />
  </AnimatePresence>
</div>
```

`direction` is 1 for Next and -1 for Back. In plain CSS the entering step needs a start state: `@starting-style`, or a class added one frame after insertion.

**M11. Stagger groups.** Items that enter together arrive one after another so the eye reads them in order.
- List rows: 30ms apart. At 200ms apart a four-row list takes over a second.
- A few larger items (a fan of three action buttons): 50-70ms (`stagger(0.07)`).
- A detail on a moving card (a badge on a notification) trails the card by about 50ms and settles a beat later.

```js
import { animate, stagger } from "motion";
animate("li", { opacity: [0, 1], y: [8, 0] }, { duration: 0.2, ease: [0.32, 0.72, 0, 1], delay: stagger(0.03) });
```

**M12. Delay only the first tooltip.** The first tooltip waits (about 600ms). Once one is open, moving to the next shows it at once, with no delay and no animation. After the pointer leaves the group for a moment, the delay comes back.

```jsx
<Tooltip.Provider delayDuration={600} skipDelayDuration={300}>  {/* Radix */}
```

```css
/* Radix marks tooltips opened inside the skip window: show them without animation */
.tooltip[data-state="instant-open"] { animation: none; }
```

Base UI sets the delay on `Tooltip.Provider` with `delay`.

**M13. Animate `height: auto`.** Accordions snap open because `auto` can't be interpolated. Opt in:

```css
:root { interpolate-size: allow-keywords; }
.answer { height: 0; overflow: clip; transition: height 250ms var(--ease-in-out-strong); }
.open .answer { height: auto; }
```

Browsers without `interpolate-size` snap. Where the accordion must animate everywhere, use the grid technique:

```css
.answer-wrap { display: grid; grid-template-rows: 0fr; transition: grid-template-rows 250ms var(--ease-in-out-strong); }
.open .answer-wrap { grid-template-rows: 1fr; }
.answer-wrap > .answer { overflow: hidden; }
```

**M14. The same object, not a replacement.** When a card expands into a detail view, the card itself grows and moves into place (Motion's shared `layoutId`, or the View Transitions API). Fading out one element and fading in another breaks continuity.

## Feedback

**M15. Press feedback.** Buttons scale down slightly while pressed.

```css
button { transition: scale 150ms var(--ease-out); }
button:active { scale: 0.97; }
```

Tailwind: `transition-transform duration-150 ease-out active:scale-[0.97]`.

**M16. Confirm success.** Swap the label ("Save" to "Saved", overlapping per M9) and add one quick pulse: scale to about 1.04 and back over about 200ms, once. For a moment that matters more, add a small secondary flourish (a ring expanding from the button, a few sparks fading within 400ms) that backs up the main change without delaying it. A state morph is the polished form: Download shrinks into a circular progress ring, then expands into "✓ Done".

**M17. Shake on error.** A wrong password turns the field red and shakes it horizontally, so the error is obvious.

```js
field.classList.add("error");
animate(field, { x: [0, -10, 10, -6, 6, -3, 0] }, { duration: 0.36 });
```

```css
@keyframes shake {
  17% { translate: -10px; } 33% { translate: 10px; } 50% { translate: -6px; }
  67% { translate: 6px; }   83% { translate: -3px; }
}
.field.error { animation: shake 360ms ease-out; } /* re-add the class to replay */
```

**M18. Blur icon swaps.** A crossfade between two icons shows both at once as a double image. Blur and scale them through the swap so it reads as one shape changing.

```jsx
<AnimatePresence mode="popLayout" initial={false}>
  <motion.span
    key={copied ? "check" : "copy"}
    initial={{ opacity: 0, scale: 0.5, filter: "blur(4px)" }}
    animate={{ opacity: 1, scale: 1, filter: "blur(0px)" }}
    exit={{ opacity: 0, scale: 0.5, filter: "blur(4px)" }}
    transition={{ type: "spring", duration: 0.3, bounce: 0 }}
  >
    {copied ? <Check /> : <Copy />}
  </motion.span>
</AnimatePresence>
```

Any crossfade that still looks off improves with about 2px of `filter: blur()` mid-transition.

**M19. Roll changing numbers.** A value that changes in place (a counter, a multiplier, a price) rolls its digits like an odometer instead of swapping. NumberFlow (`@number-flow/react`) does this. Stats that appear on a page count up from a lower value and ease out onto the real one. Pair it with tabular figures (T8).

## Gestures

**M20. Track the pointer 1:1 while held.** During a drag, the slider thumb or sheet sits exactly under the pointer. No easing or tween while the finger is down; it makes the element lag and chase.

**M21. Hand the release velocity to a spring.** After a flick, a fixed-duration tween ignores how fast the user threw it. Continue with a spring that starts at the release velocity:

```js
animate(y, 0, { type: "spring", duration: 0.5, bounce: 0, velocity: y.getVelocity() });
```

**M22. Rubber band past the bounds.** Dragging past the end of a carousel or sheet keeps moving with growing resistance, then springs back on release. A hard stop feels broken.

```js
// pull: px dragged past the end
const over = Math.max(0, pull - 12);      // 12px dead zone
offset = 64 * (over / (over + 150));      // approaches 64px, never passes it
// on release, spring offset back to 0
```

## Physical motion

**M23. Travel along arcs.** Objects that fly somewhere (add to cart, a file moving between lists) follow a curve, not a straight line. A rise of about 32px over a short move is enough.

```js
// horizontal move: lift y in the middle
animate(el, { x: [0, dx], y: [0, -32, 0] }, { duration: 0.5, ease: "easeInOut" });
// diagonal move: a different easing per axis bends the path
animate(el, { x: dx, y: dy }, { duration: 0.5, x: { ease: "easeInOut" }, y: { ease: "easeOut" } });
```

At the peak, scale the object up (`scale: [1, 1.3, 1]`) and grow its shadow, so it lifts off the page and lands.

**M24. Weight and follow-through.**
- A knob or pill moving fast stretches along its motion by about 12% (`scaleX` 1.12, `scaleY` 0.89, keeping area) and returns to round as it settles.
- Something landing squashes briefly (wider and shorter), then recovers.
- Inner parts keep moving after the container stops and settle a beat later: a toast's icon and text, a card's badge (M11).
- A big exit gets a small wind-up first: a send icon pulls back a few pixels for about 100ms, then flies off.

Use these on playful or rare moments. Productive UI stays plain (M6).

**M25. Give 3D flips perspective.** A card flipping on its Y axis without perspective just squashes flat.

```css
.flip       { perspective: 700px; }
.flip-inner { transform-style: preserve-3d; transition: rotate 300ms var(--ease-in-out); }
.flip.flipped .flip-inner { rotate: y 180deg; }
.flip-face  { position: absolute; inset: 0; backface-visibility: hidden; }
.flip-back  { rotate: y 180deg; }
```

**M26. Reveal with masks and clips, not fades.** Content that appears can wipe in with `clip-path: inset(0 100% 0 0)` to `inset(0)`. In a segmented control with a sliding pill, render the labels twice: gray underneath and white on top, with the top layer clipped to the pill's rectangle and animated with it. The label color then changes exactly where the pill covers it, instead of both labels crossfading.

## Performance and robustness

**M27. Animate `transform` and `opacity`.** Animating `top`, `left`, `width`, `height` or margins makes the browser lay out and repaint every frame. Move with `translate`/`transform`, fade with `opacity`, and add `filter` sparingly. `height: auto` is the one exception, handled by M13. Name the transitioned properties instead of `transition: all`.

**M28. Fix one-pixel shakes.** An element that jumps by 1px at the start or end of a transform animation is being moved between CPU and GPU rendering. `will-change: transform` keeps it on the GPU. Only on elements that animate.

**M29. Hover safely.**
- Put `:hover` on a parent that doesn't move and animate a child. If the hovered element itself moves, it slides out from under the cursor and the hover flickers on and off.

  ```css
  .card:hover .card-inner { translate: 0 -4px; }
  ```

- Fingers can't hover; on touch a tap leaves the hover state stuck. Wrap hover effects in `@media (hover: hover) and (pointer: fine)`. Tailwind v4's `hover:` already applies only when hover is supported. In v3 set `future: { hoverOnlyWhenSupported: true }`.

**M30. Switch themes without transitions.** Changing the theme fires every color transition at once, at different speeds, and the screen goes muddy for a moment. Turn transitions off during the switch.

```css
.theme-switching, .theme-switching *, .theme-switching *::before, .theme-switching *::after {
  transition: none !important;
}
```

```js
root.classList.add("theme-switching");
root.dataset.theme = next;
getComputedStyle(root).opacity;                     // apply styles with transitions off
setTimeout(() => root.classList.remove("theme-switching"), 1);
```

`next-themes` does this with `disableTransitionOnChange`.

**M31. Respect reduced motion.** Under `prefers-reduced-motion: reduce`, drop movement (slides, scale, parallax, shake) and keep opacity, color changes and instant state feedback. In Motion, `<MotionConfig reducedMotion="user">`.
