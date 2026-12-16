# Craft verification

- **Typography:** Make display, body, data and control roles legible through size, weight, spacing and measure. Use deliberate font choices consistent with the existing brand and accessibility needs. Audit repeated eyebrow labels, gratuitous emphasis and monospaced text outside appropriate roles.
- **Color:** Name tokens by role. Check body text contrast against its actual rendered background, including interactive states. Avoid near-duplicate accents that obscure which color is actionable.
- **Layout:** Establish a focal point and use spacing and alignment to group related content. Choose a small, coherent radius scale. Test small and large views, zoom, longer copy and independent component resizing.
- **Motion:** Tie animation to feedback, continuity or orientation. Test normal motion, interruption and reduced motion. Prefer transform and opacity where practical and measure costly effects when they matter. Use durations and easing appropriate to the interaction.
- **Resilience and behavior:** Prefer logical properties and flexible sizing where they solve a real issue. Use container queries where component width varies independently. Check keyboard, touch, focus restoration, error states, destinations and accessible state at the widths where the interaction is used.
- **Tokens:** Use the project's existing token system. For a new system, document reference values, semantic roles and component aliases where useful. Avoid adding aliases that duplicate an existing role.
