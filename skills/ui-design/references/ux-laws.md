# UX laws as concrete patterns

Each law comes with a component change it suggests. Further reading: Jon Yablonski's Laws of UX. Laws covered elsewhere: proximity (L2), common region (L3), Von Restorff (L5), Fitts's law and hit areas (L8, L9), frequency of use (M2).

## Contents

- Responsiveness and states: U1-U3
- Forms and input: U4-U9
- Choices and navigation: U10-U17
- Guidance and moments: U18-U23

## Responsiveness and states

**U1. Respond within 400ms (Doherty threshold).** Past 400ms an action feels slow. Acknowledge every action at once: optimistic updates ("✓ Saved" at 100ms, reconcile later), a pressed state, then a progress indicator if the work really takes longer. A spinner that runs for two seconds on Save is a design problem first.

**U2. Every data view has its states.** Loading shows skeleton rows shaped like the content, not an empty table. Empty states say what goes here and offer the first action: "No projects yet", one line on what projects are for, and a "+ New project" button, not "No projects found." Errors say what happened and what to do.

**U3. Say what it does.** Buttons name the result: "Pay $48.00" with a lock icon, not "Submit"; "Create account", not "Continue". Headlines state what the product does ("Cited answers from papers"), not a mood (S7).

## Forms and input

**U4. Labels above fields, not placeholders.** A placeholder disappears as the user types and leaves no label. Use a persistent label above every field. A placeholder may show an example format.

**U5. Accept messy input, return clean output (Postel's law).** A date field accepts "15 jan 2026" and shows "Thursday, 15 January 2026" instead of erroring "Use YYYY-MM-DD". Trim spaces, accept pasted formats, normalize, then show the result so the user can check it.

**U6. Chunk long values (Miller's law).** Card numbers in groups of four (`4532 0151 1283 0366`), phone numbers in their local grouping (`415 555 0132`), codes in pairs or triples. In display and while typing.

**U7. Preselect the sensible default (default effect).** Most people keep what is selected. A shipping choice starts on "Standard, free" so Continue is enabled. Pick the default that serves the user, not the one that tricks them.

**U8. Let the app carry the complexity (Tesler's law).** Time zone, language, currency, country and the like are inferred and pre-filled, shown with a way to change them, instead of a long select starting at "(UTC-12:00) Baker Island".

**U9. Make tasks quicker than expected (Parkinson's law).** One-time codes fill from SMS (`autocomplete="one-time-code"`) and from paste into all boxes at once. Addresses autocomplete. Every field that can be skipped or inferred is.

## Choices and navigation

**U10. Show the basics first (progressive disclosure).** A "New event" form shows date and time plus "More options"; repeat, location, guests, alerts and notes open on request.

**U11. Size by usage (Pareto principle).** About 20% of features get 80% of use. Make the top tools large and prominent (Crop and Filter as big tiles) and the long tail small (an icon row). The same applies to over-detailed dashboards (S22): lead with the few numbers people act on.

**U12. Fewer choices, faster decisions (Hick's law).** Four big options beat a grid of sixteen. Cut, group or recommend before showing everything.

**U13. Recognition over recall.** On focus, an empty search box shows recent searches or suggestions instead of "Type to search". Show options instead of asking people to remember them.

**U14. Same function, same style (law of similarity).** Edit, Share, Copy and Archive are one kind of action, so they share one button style. A different style means a different kind of action. This is what a button system is for (S26).

**U15. Put things where people expect them (Jakob's law).** Logo top left, cart and account top right, search at the top, primary action bottom right in dialogs. Novel layouts cost every user a moment of confusion.

**U16. First and last positions are remembered (serial position effect).** The item you most want noticed (Upgrade, the key nav entry) goes first or last in a list rather than in the middle.

**U17. Connect sequences (uniform connectedness).** Order steps (Ordered, Packed, Shipped, Delivered) are joined by a line, colored up to the current step and gray after it, so they read as one sequence.

## Guidance and moments

**U18. Show progress and open loops (Zeigarnik and goal-gradient effects).** Onboarding becomes a checklist with done items checked and dimmed, open items emphasized, and "3 of 5" in the corner. Progress toward a goal is visible and names the remaining distance: 9 of 10 stamps and "1 more for a free coffee".

**U19. Teach in context (paradox of the active user).** Nobody reads a five-step tour. Replace up-front tours and blocking modals with a hint at the point of action ("Tap + to add a task" next to the button) while the app stays usable.

**U20. Fewer parts (Occam's razor).** When two designs work, ship the one with fewer elements. A hero is a headline, one line of support and one CTA, without the badge, gradient text, checklist, second button and avatar row.

**U21. Simple charts, direct labels (law of Prägnanz, cognitive load).** Flat 2D charts with a few restrained colors, no 3D or exploded pies. Label lines and segments directly at their ends instead of with a legend the eye has to match.

**U22. Invest in the peak and the end (peak-end rule).** People judge a flow by its best moment and its ending. A payment success is a big check, "$240 sent", the recipient and a clear "Done" button, not one line of plain text and a link.

**U23. Polish is usability (aesthetic-usability effect).** The same content with real hierarchy, spacing, radius, a proper primary button and readable secondary text is perceived as easier to use, and people forgive its small flaws. Treat visual polish as part of the feature.
