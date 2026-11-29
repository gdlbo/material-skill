# Material 3 Web Implementation Recipes

Keep the project's existing Material implementation and use its public theme and component APIs. These recipes describe behavior that works even without Android Expressive component parity; see [platform guidance](web.md#select-an-implementation).

## Dropdowns and menus

For a short single-choice field, start with a labeled native `<select>` or the library's select component. Give options stable values, preserve selection on cancel, and keep field help and validation associated with the control. For an editable suggestion list use a tested combobox and follow the [ARIA APG combobox pattern](https://www.w3.org/WAI/ARIA/apg/patterns/combobox/); support typing, arrows, Enter, Escape, and distinguish highlighted from committed options. For commands use the library's menu button/menu pair, not a `<select>` that triggers irreversible work. Check popup clipping, scroll anchoring, keyboard dismissal, and focus restoration.

## Dialogs and bottom sheets

Prefer the library dialog or a native `<dialog>` opened with `showModal()`. For a sheet, position that same modal surface at the viewport bottom at narrow widths, using a themed surface and logical top-corner radii. Choose a centered modal or anchored menu at wider widths if that better fits the task; don't add an Android-look sheet by default.

- Give the overlay an accessible name using its visible title; choose initial focus based on the task (prefer the safe action for a short destructive confirmation). Keep a visible close/cancel path.
- Keep background content inert while modal, handle Escape and close consistently, and restore focus to the invoking control or its logical successor. A drag handle is optional decoration unless there is a fully accessible equivalent interaction.
- Bound height to the available viewport, keep overflow inside the sheet, and account for safe-area insets and the virtual keyboard. Test zoom, narrow widths, long labels, and whether the focused element and action remain reachable.
- Style the scrim through the component API or `::backdrop`; do not add `backdrop-filter` or use translucency as the content surface. For non-modal panels, do not trap focus or make the underlying page inert.

See the [ARIA APG modal dialog pattern](https://www.w3.org/WAI/ARIA/apg/patterns/dialog-modal/) and the [native dialog reference](https://developer.mozilla.org/en-US/docs/Web/HTML/Reference/Elements/dialog).

## Loading and live status

Use `<progress>` with a label, adding `value` only for measurable work. Set `aria-busy` on a region while it is being updated if deferring announcements helps; keep a status live region outside that busy subtree when pending text needs to be announced during the update. Keep that live region mounted and update it only on meaningful state transitions. When showing placeholders, hide the placeholder visuals from assistive technology and preserve real focusable elements if they still work. Respect `prefers-reduced-motion`; an unmoving skeleton or text status is valid. Verify keyboard-only operation and a real screen reader before claiming the flow is accessible.
