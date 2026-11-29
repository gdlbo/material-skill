# Material UI Anti-Patterns

Use this as a review pass after the workflow works. Identify the concrete problem (hierarchy, semantics, accessibility, feedback, or adaptation) before proposing a visual change.

| Avoid | Do instead |
| --- | --- |
| A settings page with every row nested in a rounded outlined card | Align the rows in a single surface; use a section title, spacing, or one divider for grouping. Keep an outlined control's own functional boundary. |
| One giant radius and shadow everywhere | Use the component's shape family and defaults; assign tonal and shadow depth separately. See [style tokens](style-tokens.md). |
| An Expressive accent or morph on every interaction | Spend expression on a meaningful moment such as the primary action or feedback; compare the same flow with reduced motion. |
| Floating-label simulators that lose the accessible field name or turn red without an error description | Use a real field with a persistent label and supporting text tied to the input. |
| An icon-only filter trigger that opens an unlabeled, drag-only sheet | Name the trigger and sheet; expose close, useful focus behavior and an accessible selection model. See [component decisions](component-specs.md). |
| Opening a dialog for a routine refresh, or replacing loaded content with a full-page spinner | Keep usable content and show scoped feedback; put retry where the failure occurred. See [loading states](components-and-loaders.md). |
| Progress bars that advance on a timer because the operation has no measured progress | Show indeterminate feedback with meaningful status and recovery; move to determinate only when units are real. |
| A phone layout stretched wide, or a navigation bar and rail competing for the same destinations | Adapt the navigation presentation while preserving the current destination and hierarchy; test resizing with real state. |
| Claiming compliance from a screenshot or a successful compile | Exercise focused/selected/disabled/loading, error and recovery states, keyboard or TalkBack, long labels, relevant sizes, and reduced motion. Report observed versus unverified behavior. |
