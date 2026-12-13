# Text reveal

**Use when:** Introduce a short text block without impeding reading.

## Implementation recipe

Keep text readable in default CSS; progressively enhance a single wrapper using a small opacity/translateY transition when triggered. Do not split text into inaccessible letters or hide until JavaScript runs; preserve logical DOM order.

Use a static equivalent when `prefers-reduced-motion: reduce` applies; avoid hiding content or changing semantic state in animation callbacks. For JS, check `matchMedia('(prefers-reduced-motion: reduce)')` and cancel pending decorative effects on preference change or teardown.

## Verify in the target interface

Check content visible without JS, no delayed essential text, no horizontal overflow. Test ordinary motion, reduced motion and rapid interruption; inspect rendered behaviour rather than CSS alone.

Source: effect name from the owner-supplied Charles Liu screenshot; original framework-authored recipe, not copied video code. Optional draft guidance; no standalone demo, external dependency or browser-tested implementation supplied.
