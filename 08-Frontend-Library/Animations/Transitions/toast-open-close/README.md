# Toast open/close

**Use when:** Communicate nonblocking status or completion.

## Implementation recipe

Use an appropriate status/live region and optional labelled dismiss button. Animate a small translateY/opacity entrance and exit, remove on finish with cancellation cleanup; don't steal focus. Keep important errors available until acknowledged.

Use a static equivalent when `prefers-reduced-motion: reduce` applies; avoid hiding content or changing semantic state in animation callbacks. For JS, check `matchMedia('(prefers-reduced-motion: reduce)')` and cancel pending decorative effects on preference change or teardown.

## Verify in the target interface

Check repeated messages, dismissal and focus recovery; no lost information under reduced motion. Test ordinary motion, reduced motion and rapid interruption; inspect rendered behaviour rather than CSS alone.

Source: effect name from the owner-supplied Charles Liu screenshot; original framework-authored recipe, not copied video code. Optional draft guidance; no standalone demo, external dependency or browser-tested implementation supplied.
