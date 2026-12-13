# Motion and micro-interaction

Use motion to show a causal relationship: action acknowledgement, state transition, entry/exit, orientation or change in hierarchy. Start with a static interface that works. Add motion only where it supports an understandable outcome. Prefer properties that avoid unnecessary layout work when suitable; inspect performance rather than assuming an animation is cheap. Short feedback often feels better than elaborate delays; choose timing for the actual movement and task.

Do not animate every section into view, delay access to content, force scroll-jacking or trap users in decorative transitions. Support reduced-motion preferences and ensure the state change remains clear when animation is removed. Avoid repetitive autoplay unless justified and controllable. On hover, provide equivalent keyboard access and meaningful touch behaviour; never require hover to discover an essential action. Do not animate a fake progress indicator as though it reflects real work.

Evidence: test normal/reduced motion, rapid repeated actions and interrupted transitions. Check focus, state restoration and real device performance. Use MDN reduced-motion guidance and the frontend library only as starting points.

Owner emphasis: verify that the intended animation actually triggers and ends. Test ordinary motion as well as reduced motion; check rapid reversal, navigation and script failure. A CSS declaration is not evidence of rendered behaviour. Remove non-working or pointless motion rather than piling on more effects.

Optional high-craft effects: when an interface benefits from motion, search by the actual interaction (e.g. checkbox check, text state swaps or toast open/close), or consult the short catalogue at `08-Frontend-Library/Animations/Craft-Effects.md`. Retrieve only the selected recipe. These are options, not mandatory effects; the static interface must work first.

For specialist video, mathematical animation, pixel art, beat synchronisation, 3D rendering or physics, search the external-project index or consult `04-Resource-Bank/External-Resources/Candidates/Motion-Graphics/README.md` only when the brief calls for it. Do not install a specialist runtime to implement a simple interface effect.

**END OF MODULE**
