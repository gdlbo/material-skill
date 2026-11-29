# Compose Material 3 Implementation Recipes

These patterns target `androidx.compose.material3:material3` `1.5.0`. Check your installed signatures and opt-ins before copying. Snippets omit imports and app-owned state holders; use [source links](sources.md#android-compose) for version and toolchain checks.

## Read-only exposed dropdown

Use `ExposedDropdownMenuBox` for a field that commits one value, not for standalone commands. Hoist the selected value; keep expansion UI state local. This example assumes unique display strings; use stable IDs for real options and localize labels.

```kotlin
@Composable
fun SortField(selected: String, options: List<String>, onSelect: (String) -> Unit) {
    var expanded by remember { mutableStateOf(false) }
    ExposedDropdownMenuBox(expanded = expanded, onExpandedChange = { expanded = it }) {
        OutlinedTextField(
            value = selected,
            onValueChange = {},
            readOnly = true,
            singleLine = true,
            label = { Text("Sort by") },
            trailingIcon = { ExposedDropdownMenuDefaults.TrailingIcon(expanded = expanded) },
            modifier = Modifier.menuAnchor(ExposedDropdownMenuAnchorType.PrimaryNotEditable),
        )
        ExposedDropdownMenu(expanded = expanded, onDismissRequest = { expanded = false }) {
            options.forEach { option ->
                DropdownMenuItem(
                    text = { Text(option) },
                    modifier = Modifier.semantics { this.selected = option == selected },
                    onClick = {
                        expanded = false
                        onSelect(option)
                    },
                )
            }
        }
    }
}
```

For editable suggestions use `PrimaryEditable` and `SecondaryEditable` on the appropriate anchors, keep IME focus, and distinguish the search term from selection. For an actions menu use `DropdownMenu` instead. Verify long labels, Back/Escape, keyboard selection, and the announced label and selected state; preserve a clear visual selection cue in the application's option rows.

## Modal bottom sheet

Use one screen-owned visibility state; host the sheet in composition only while open. In `1.5.0`, `ModalBottomSheet` and `rememberBottomSheetState` require `ExperimentalMaterial3Api`. This two-stop example is for a short task where dismissal never needs confirmation.

```kotlin
@OptIn(ExperimentalMaterial3Api::class)
@Composable
fun FilterSheet(open: Boolean, onClosed: () -> Unit) {
    if (!open) return
    val sheet = rememberBottomSheetState(
        initialValue = SheetValue.Hidden,
        enabledValues = setOf(SheetValue.Hidden, SheetValue.Expanded),
    )
    val scope = rememberCoroutineScope()
    ModalBottomSheet(onDismissRequest = onClosed, sheetState = sheet) {
        TextButton(onClick = {
            scope.launch {
                sheet.hide()
                if (!sheet.isVisible) onClosed()
            }
        }) { Text("Close filters") }
        // Screen-owned filter content goes here.
    }
}
```

Make `onClosed` idempotent. If partial expansion helps, enable it and test reachable content/actions at each stop. Do not hide the sole exit below scrollable content. Check large font, landscape, focus after dismissal, gesture navigation, and IME/inset handling; avoid duplicate padding.

If unsaved changes require confirmation, don't use `onDismissRequest` as the only guard: the sheet may already be hidden. While dirty, disable built-in dismissal with `ModalBottomSheetProperties(shouldDismissOnBackPress = false, shouldDismissOnClickOutside = false)` and `sheetGesturesEnabled = false`; hide the now-inactive drag handle. Provide a visible Close or Cancel action that requests confirmation **before** hiding or removing the sheet. If Back is also meant to request confirmation, route it through the same decision in the applicable host and verify it cannot exit the underlying screen. If the sheet can't support a reliable exit flow, choose a dialog or full screen.

## Dialogs

Use `AlertDialog` for a short blocking decision. Give the confirm action a specific label and route both dismissal paths to the state owner. Localize labels in production.

```kotlin
@Composable
fun DiscardDraftDialog(onKeepEditing: () -> Unit, onDiscard: () -> Unit) {
    AlertDialog(
        onDismissRequest = onKeepEditing,
        title = { Text("Discard draft?") },
        text = { Text("Your unsaved changes will be lost.") },
        confirmButton = { TextButton(onClick = onDiscard) { Text("Discard") } },
        dismissButton = {
            TextButton(onClick = onKeepEditing) { Text("Keep editing") }
        },
    )
}
```

Have the caller remove the dialog when the decision is resolved. If confirmation submits async, gate duplicates at the state owner, retain inputs on failure, and offer recovery in the same context. Use `Dialog` only when built-in slots cannot express the interaction; supply sizing, content surface, labels, and focus behavior yourself. Restore focus to the trigger or a sensible successor if it disappeared.

## Loading, refresh, and fields

- Determinate work: `LinearProgressIndicator(progress = { fraction.coerceIn(0f, 1f) })`, with `fraction` derived from real work. Omit `progress` for indeterminate work. Use `LoadingIndicator()` only when Expressive fits and the project accepts its `ExperimentalMaterial3ExpressiveApi` opt-in in `1.5.0`; a stable circular indicator is the fallback. Check wavy variants individually rather than assuming the artifact's stable channel guarantees them.
- Refresh: wrap the existing scrollable content in `PullToRefreshBox(isRefreshing = refreshing, onRefresh = onRefresh)`. Update `refreshing` from the real request, deduplicate refresh events and leave previous data/scroll position intact. Supply an accessible non-gesture route where needed.
- New non-sensitive fields: consider `rememberTextFieldState()` with a state-based `TextField`/`OutlinedTextField` overload where supported. Apply user-input constraints with `InputTransformation` and display-only formatting with `OutputTransformation`. Keep labels, `isError`, and localized supporting text; do not migrate a working value-based form as a cosmetic change.
- Passwords: `rememberTextFieldState()` uses saveable state and saves the entered text. Use an appropriate secure control with non-saveable state, for example `val password = remember { TextFieldState() }` passed to `SecureTextField(state = password, ...)`. Masking is not a storage policy; keep secrets out of `Bundle`, drafts, and logs.
- Check TalkBack labels, error announcement, IME Next/Done, non-sensitive draft restoration, and duplicate submission.
