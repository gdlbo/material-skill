# Loading and screen states

One job: every reachable screen state. Indicators: [loading and progress](components/loading-and-progress.md).

- Enumerate states before coding: initial loading, content, refreshing (content stays usable), empty (with a next action), error (with retry), offline (with cached content where possible), success, and partial/degraded.
- Delay indicators for fast operations so they do not flash; determinate progress when duration is known, indeterminate otherwise. Progress is honest — never fake percentages.
- Refresh keeps existing content visible and interactive; stale data is labelled, not silently presented as fresh.
- Empty is a designed state: what is missing, why, and the primary action to fix it. Error states name the problem in plain language and offer retry; technical detail goes to logs.
- State survives rotation/resize/navigation; in-flight work is cancelled or deduplicated at the state boundary, not by disabling the whole screen.
- Skeletons only where layout is predictable; otherwise a contained loading indicator. Reduced motion keeps a static busy cue. [MUST: platform/a11y]

Stop: a screen with only the happy-path state is unfinished.
