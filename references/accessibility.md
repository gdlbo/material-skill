# Accessibility

One job: the non-negotiables. [MUST: platform/a11y] applies to every rule here.

- Targets ≥48dp (Android) / equivalent pointer targets on web/desktop; spacing prevents accidental activation.
- Contrast: text pairs meet WCAG AA (4.5:1 body, 3:1 large text/UI components); never color alone for state or meaning. See [color](color.md).
- Every interactive element has an accessible name and exposed state (selected, checked, expanded, disabled reason where relevant). Icon-only controls are labelled; decorative images are hidden from assistive tech.
- Keyboard: full operation without pointer, visible focus, logical order, escape closes overlays and returns focus. Overlays (dialog, sheet, menu, drawer) manage focus deliberately.
- Font scaling/zoom to 200% without loss of content or actions; long localized labels wrap. See [typography](typography.md).
- Reduced motion honored; flashing/auto-playing content avoided; time limits (snackbar undo) are generous. See [motion](motion.md).
- Screen reader pass on the primary flow is part of verification, not a follow-up. Report what was actually checked; see [verification](verification.md).

Stop: shipping a primary flow that keyboard or screen reader cannot complete.
