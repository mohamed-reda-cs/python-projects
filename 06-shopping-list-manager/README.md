# Shopping List Manager (مدير المشتريات)

An interactive terminal app for managing a shopping list.

## What it does

Shows a four-option menu and keeps running until the user chooses to exit:

1. **Show the list**: numbered with `enumerate`.
2. **Add an item**: rejects empty input (`strip()` then a check).
3. **Delete an item**: shows the list first, then removes the item only if it
   is actually in the list.
4. **Exit**: ends the loop with `break`.

Any other choice prints an error and shows the menu again.

## Concepts

`while True`, `if / elif / else`, lists, `enumerate()`, `append()`,
`remove()`, input validation.

## How to run

```
python3 shopping_list_manager.py
```

Known limitation: items are deleted by name, so if the same name appears twice
only one entry can be removed at a time. Deleting by number is the natural
next step.
