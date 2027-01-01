# Forms

One job: collecting and validating input. Field components: [text fields](components/text-fields.md), [checkbox](components/checkbox.md), [radio buttons](components/radio-buttons.md), [switch](components/switch.md), [menus](components/menus.md) (select), [date pickers](components/date-pickers.md), [time pickers](components/time-pickers.md).

- One column, labels always visible, fields grouped by meaning with headings; required vs optional is stated once and consistently.
- Choose the control by the value: fixed set → radio/segmented/menu by count and label length; boolean applied on submit → checkbox; boolean immediate → switch; free text → text field; date/time → picker plus input where typing is faster.
- Validate on blur and submit, not on every keystroke; errors are inline, specific, linked to the field, and announced. Never clear user input on error. Drafts survive navigation and process death where the platform expects it.
- Keyboard/IME: correct input type, autofill hints, next/done actions, insets keep the focused field and submit action visible.
- Submit: prevent duplicate submission at the state boundary; show progress on the action; success and failure both have a visible, announced outcome. See [loading and states](loading-and-states.md).
- Long forms: sections or steps with progress, not one endless scroll; destructive/reset actions separated from submit.

Stop: a form that cannot be completed with keyboard and screen reader is not done.
