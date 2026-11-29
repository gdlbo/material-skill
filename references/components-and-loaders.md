# Components, Loading, and Screen States

Choose feedback from the user's task, expected wait, and available data. Time bands below are starting heuristics, not Material spec thresholds. Tune them from actual latency and usability; prefer existing platform defaults.

| Situation | Pattern |
| --- | --- |
| Response is typically under about 200 ms | Give immediate input feedback, but delay the busy indicator enough to avoid flashing it. Guard duplicate actions immediately, regardless of indicator delay. |
| Brief unpredictable wait (roughly 200 ms to 5 s) | Show a local indeterminate progress indicator or, if supported, an Expressive `LoadingIndicator`. Keep action label/geometry stable; communicate what is pending. |
| Long, measurable task | Prefer determinate linear/circular progress from real work units. Wavy styling is optional and version-dependent; it does not change progress semantics. Keep units and fraction honest. |
| Long, unmeasurable task | Keep indeterminate feedback with a useful status, a cancel path if possible, and a way to recover from timeout/failure. Never invent a percentage. |
| First load with predictable structure | Use a small number of geometry-matched skeletons or progressively reveal ready regions. Hide decorative placeholders from assistive technology; expose one meaningful status. Avoid perpetual shimmer and provide a static reduced-motion treatment. |
| First load with unknown structure | Give a labeled indicator in the affected region rather than inventing a placeholder layout. Keep relevant navigation usable. |
| Refresh with existing content | Keep usable content and scroll position. Use local refresh feedback; for pull-to-refresh, also offer a non-gesture refresh action where users need it. A failed refresh should not erase successful data. |

Prefer one indicator per logical operation. Scope busy semantics to the affected region, announce meaningful changes rather than each animation tick, and do not move keyboard focus just to announce progress. On web use labeled native `<progress>` (omit `value` when indeterminate) or the installed component's equivalent; use a separate status for meaningful updates. On Android check the actual progress semantics with TalkBack. See [Compose recipes](implementation-compose.md#loading-refresh-and-fields) and [web recipes](implementation-web.md#loading-and-live-status).

## State matrix

| State | What stays visible | What users can do |
| --- | --- | --- |
| Initial loading | Screen identity and available navigation | Leave or cancel if applicable |
| Ready / refreshing | Current content and controls that still work | Continue using data; retry refresh after a failure |
| Empty | The reason, such as no records yet or no matches for this filter | Create/import, clear filters, or return to another view |
| Blocked / missing permission | What is unavailable and why, without implying the user's data is empty | Grant permission if appropriate, choose an alternative, or leave |
| Error / offline | Useful cached content if trustworthy; otherwise persistent explanation | Retry, cancel, or use available offline actions; preserve eligible inputs |
| Submitting | The user's draft and action context | Prevent duplicate dispatch; offer cancellation only when it is real |
| Success | Result in context | Continue; offer undo when recoverable |

Test fast and slow completion, failure, repeated taps, stale responses, navigation away, and reduced motion. Check that transitioning from loading to empty, content, or error does not jump layout or strand focus. Use [component decisions](component-specs.md) to pick the container rather than adding a modal around routine background work.
