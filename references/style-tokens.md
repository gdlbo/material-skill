# Style tokens

One job: the single home for token roles. Component files name roles; values come from the platform theme, never copied into app code.

- **Color roles:** primary, on-primary, primary-container, on-primary-container; secondary/tertiary families likewise; error family; surface, on-surface, on-surface-variant; surface-container-lowest/low/container/high/highest; outline, outline-variant; inverse-surface, inverse-on-surface, inverse-primary; fixed roles (primary-fixed etc.) where the platform provides them. Pairing rules: [color](color.md).
- **Typography roles:** display/headline/title/body/label × large/medium/small, plus emphasized variants where Expressive type is used. Usage: [typography](typography.md).
- **Shape scale:** extra-small, small, medium, large, extra-large, full — applied by component role from the theme. Usage: [shape and containment](shape-and-containment.md).
- **Elevation:** levels 0–5 as tone first, shadow for floating components only. Usage: [elevation](elevation.md).
- **Motion tokens:** spatial/effects easing and duration tokens from the chosen scheme (standard or expressive). Usage: [motion](motion.md).
- **Spacing/density:** 4dp rhythm; density modes change target/padding, not meaning. Touch density keeps 48dp targets.

[DEFAULT: overridable] Keep platform defaults unless a product or accessibility requirement justifies an override; record overrides in the theme, not per component.
