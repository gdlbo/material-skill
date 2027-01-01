# Loading and progress indicators

Read this file when the task names or implies this component. Decision rules first, platform mapping last. Token values live in [style tokens](../style-tokens.md); this file names roles only.

## When to use

Showing that work is in progress: indeterminate wait, determinate progress, pull-to-refresh.

## When not to use

Not as decoration, and not hiding that content is stale.

## Variants

Loading indicator (Expressive morphing), circular/linear progress (determinate/indeterminate, wavy Expressive), contained variant.

## Anatomy

Indicator, optional label/track.

## States

[SHOULD: official] Cover every reachable state, not only the resting one: Animating, determinate value, stopped/complete.

## Token roles

primary on surface-container track; contained: primary-container. Use semantic foreground/background pairs; do not hardcode colors. See [color](../color.md) and [style tokens](../style-tokens.md).

## Accessibility

[MUST: platform/a11y] Progress has an accessible label and value when determinate; indeterminate announces busy; reduced motion keeps a non-animated cue. Touch targets are 48dp on Android; visible focus and keyboard operation are required on desktop/web. See [accessibility](../accessibility.md).

## Platform mapping

Verify the exact symbol and opt-in on the resolved library version before writing code; a stable artifact can contain experimental symbols. See [version snapshot](../version-snapshot.md).

- **Compose (Android):** LoadingIndicator / ContainedLoadingIndicator (ExperimentalMaterial3ExpressiveApi on 1.5.0), CircularProgressIndicator, LinearProgressIndicator, PullToRefreshBox.
- **Web:** md-circular-progress, md-linear-progress. Material Web (`@material/web`) is in maintenance mode; check [web](../web.md) before choosing it for new work.
- **Slint:** M3LoadingIndicator, M3ContainedLoadingIndicator, M3WavyProgress, M3CircularWavyProgress, M3LinearProgress, M3CircularProgress, M3DelayedLoader, M3PullToRefresh. Import from `@material` (material-slint); Slint language questions go to the official Slint docs, not this skill. See [slint](../slint.md).

## Do / don't

- Do: Delay showing for fast operations; keep existing content usable during refresh.
- Don't: Do not show a spinner for a known-duration determinate task.

## Checklist

- [ ] Variant chosen by interaction, not silhouette
- [ ] All reachable states implemented or explicitly out of scope
- [ ] Token roles only, no hardcoded colors/sizes copied from defaults
- [ ] Accessible name, state, focus, and target size verified
- [ ] Long localized labels, font scaling/zoom, dark and dynamic color checked
- [ ] Platform symbol and opt-in verified on the resolved version

## Stop conditions

Stop if there is no real async work — fix the jank instead.

## Sources

- Material 3 component guidance: https://m3.material.io/components/progress-indicators/overview
- Source catalog and freshness rules: [sources](../sources.md)
