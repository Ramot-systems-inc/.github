[**TypeDoc API**](../../../../../../index.md)

***

[TypeDoc API](../../../../../../index.md) / [components/schedule/calendar/calendar/slot-context-menu](../index.md) / OpenSlotContextMenu

# Type Alias: OpenSlotContextMenu

> **OpenSlotContextMenu** = (`slot`, `clientX`, `clientY`, `gaps`) => `void`

Defined in: [ui/src/components/schedule/calendar/calendar/slot-context-menu.tsx:14](https://github.com/Ramot-systems-inc/Bluz/blob/a42e09613a592a44f64e725b03db997b5441cc54/ui/src/components/schedule/calendar/calendar/slot-context-menu.tsx#L14)

Right-click on an empty grid slot, in viewport coordinates (#859). `gaps`
are the ע"ע runs to fill around the slot: one per filtered course, or one
course-less run without a course filter; empty when the slot is covered.

## Parameters

### slot

[`PasteSlot`](../../paste/type-aliases/PasteSlot.md)

### clientX

`number`

### clientY

`number`

### gaps

[`SlotGap`](../../bucket-fill/type-aliases/SlotGap.md)[]

## Returns

`void`
