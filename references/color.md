# Color

One job: semantic color roles and pairs. Values and schemes live in [style tokens](style-tokens.md).

- [MUST: official] Always use semantic foreground/background pairs: primary/on-primary, primary-container/on-primary-container, secondary-container/on-secondary-container, tertiary-container/on-tertiary-container, error-container/on-error-container, surface/on-surface, surface-variant/on-surface-variant, inverse-surface/inverse-on-surface.
- Surface containers (surface-container-lowest … surface-container-highest) carry tonal hierarchy; prefer tone over shadow. See [elevation](elevation.md).
- Dynamic color (Material You) derives the scheme from wallpaper/seed; brand color enters as seed or fixed roles, not as hardcoded component colors. Test with dynamic color on and off, light and dark.
- Color is never the only signal: selection, error, and status also change icon, text, shape, or position. [MUST: platform/a11y]
- Avoid color noise: large saturated areas compete with the primary action. Gradients, glass, glow, and blur are not Material defaults; localize any system/media transparency and provide a readable fallback.
- Error, warning, and success are roles with text, not just red/yellow/green fills. Contrast of text pairs meets WCAG AA; see [accessibility](accessibility.md).

Stop: a hardcoded hex in component code is a bug unless it is a documented brand/media exception.
