# Motion

One job: movement that explains state change.

- [SHOULD: official] Spatial motion (position/size/shape) uses the spatial easing/spring scheme; effects motion (color/opacity) never overshoots. Expressive motion is springier; standard motion is calmer — one scheme per app, chosen deliberately. See [expressive](expressive.md).
- Motion answers "where did it come from / where did it go": shared-axis for peer destinations, container transform for opening a subject, fade-through for unrelated content. Verify transition APIs on the resolved version.
- [MUST: platform/a11y] Reduced motion: replace movement with fades/instant changes and keep meaning; never gate information on animation completing.
- Durations come from motion tokens, not magic numbers; routine workflows stay calm and labels/targets stay stable during animation.
- Loading motion is honest progress, not decoration; see [loading and progress](components/loading-and-progress.md).

Stop: animation that delays the primary action or moves its target is removed.
