[**TypeDoc API**](../../../../../../index.md)

***

[TypeDoc API](../../../../../../index.md) / [components/schedule/calendar/calendar/paste](../index.md) / pastedEventFrom

# Function: pastedEventFrom()

> **pastedEventFrom**(`copied`, `slot`): [`Event`](../../../../../../api-shared/types/event/type-aliases/Event.md)

Defined in: [ui/src/components/schedule/calendar/calendar/paste.ts:38](https://github.com/Ramot-systems-inc/Bluz/blob/a42e09613a592a44f64e725b03db997b5441cc54/ui/src/components/schedule/calendar/calendar/paste.ts#L38)

The new event a paste creates (shared by Ctrl+V and the right-click menus,
#859). It keeps the copied event's duration; with a slot it starts there and
takes the slot's room column, without one it lands 30 minutes after the
original so the copy never hides exactly under it.

## Parameters

### copied

[`Event`](../../../../../../api-shared/types/event/type-aliases/Event.md)

The event on the clipboard.

### slot

[`PasteSlot`](../type-aliases/PasteSlot.md) \| `null`

The target slot, or null.

## Returns

[`Event`](../../../../../../api-shared/types/event/type-aliases/Event.md)
