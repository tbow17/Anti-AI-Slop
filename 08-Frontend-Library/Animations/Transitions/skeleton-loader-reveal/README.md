# Skeleton loader and reveal

**Use when:** Maintain layout while real asynchronous content loads.

## Implementation recipe

Use placeholders matching expected layout, aria-hidden on skeleton and aria-busy on content region; replace only on actual resolve, set aria-busy=false and optionally fade in content for 150ms. Handle error/retry; static skeleton under reduced motion.

Use a static equivalent when `prefers-reduced-motion: reduce` applies; avoid hiding content or changing semantic state in animation callbacks. For JS, check `matchMedia('(prefers-reduced-motion: reduce)')` and cancel pending decorative effects on preference change or teardown.

## Verify in the target interface

Check fast/slow/failing responses, no fake delay or layout shift, no stuck busy state. Test ordinary motion, reduced motion and rapid interruption; inspect rendered behaviour rather than CSS alone.

Source: effect name from the owner-supplied Charles Liu screenshot; original framework-authored recipe, not copied video code. Optional draft guidance; no standalone demo, external dependency or browser-tested implementation supplied.
