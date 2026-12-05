[**TypeDoc API**](../../../../../../index.md)

***

[TypeDoc API](../../../../../../index.md) / [components/schedule/calendar/calendar/UseCalendarHandlers](../index.md) / useCalendarHandlers

# Function: useCalendarHandlers()

> **useCalendarHandlers**(`events`, `handleSaveEvent`, `handleDeleteEvent`, `setSelectedEvent`, `setOpenEventDialog`, `confirmLockedEdit?`): `object`

Defined in: [ui/src/components/schedule/calendar/calendar/UseCalendarHandlers.ts:57](https://github.com/Ramot-systems-inc/Bluz/blob/a42e09613a592a44f64e725b03db997b5441cc54/ui/src/components/schedule/calendar/calendar/UseCalendarHandlers.ts#L57)

Custom React hook to manage calendar event logic, user interactions (e.g. drag & drop, select, click),
and keyboard shortcuts (copy, paste, delete).

## Parameters

### events

[`Event`](../../../../../../api-shared/types/event/type-aliases/Event.md)[]

The current list of calendar events.

### handleSaveEvent

(`event`, `initiator?`) => `void` \| [`Event`](../../../../../../api-shared/types/event/type-aliases/Event.md) \| `undefined`

Callback when saving an event.

### handleDeleteEvent

(`eventId`, `initiator?`) => `void`

Callback when deleting an event.

### setSelectedEvent

(`event`) => `void`

State setter to select an event.

### setOpenEventDialog

(`open`) => `void`

State setter to open/close the event dialog.

### confirmLockedEdit?

(`eventIds`) => `Promise`\<`boolean`\>

Asks before a keyboard Delete/Ctrl+X touches an
event another user has open (#775). Omitted → no check.

## Returns

State and event handlers for the calendar.

### activeEvent

> **activeEvent**: [`Event`](../../../../../../api-shared/types/event/type-aliases/Event.md) \| `null`

### copiedEvent

> **copiedEvent**: [`Event`](../../../../../../api-shared/types/event/type-aliases/Event.md) \| `null`

### copyEvent

> **copyEvent**: (`event`) => `void`

#### Parameters

##### event

[`Event`](../../../../../../api-shared/types/event/type-aliases/Event.md)

#### Returns

`void`

### cutEvent

> **cutEvent**: (`event`) => `void`

#### Parameters

##### event

[`Event`](../../../../../../api-shared/types/event/type-aliases/Event.md)

#### Returns

`void`

### handleEventDrag

> **handleEventDrag**: (`changes`, `interaction`) => `void`

#### Parameters

##### changes

`EventInteractionArgs`\<[`Event`](../../../../../../api-shared/types/event/type-aliases/Event.md)\>

##### interaction?

[`GridInteraction`](../type-aliases/GridInteraction.md) = `"move"`

#### Returns

`void`

### handleSliceEvent

> **handleSliceEvent**: (`event`, `headWorkingMs`) => `void`

Cuts an event after `headWorkingMs` of working time.

#### Parameters

##### event

[`Event`](../../../../../../api-shared/types/event/type-aliases/Event.md)

##### headWorkingMs

`number`

#### Returns

`void`

### handleSlotSelect

> **handleSlotSelect**: (`slotInfo`) => `void`

#### Parameters

##### slotInfo

`SlotInfo`

#### Returns

`void`

### handleSplitAroundBreaks

> **handleSplitAroundBreaks**: (`event`) => `void`

Turns the blocks an event is drawn as around its breaks into events of
their own (#1017). The original keeps the first block; every other
block is a new event carrying the same fields.

#### Parameters

##### event

[`Event`](../../../../../../api-shared/types/event/type-aliases/Event.md)

#### Returns

`void`

### handleSplitEvent

> **handleSplitEvent**: (`event`, `atMs`) => `void`

Cuts an event at a wall-clock instant (#657).

#### Parameters

##### event

[`Event`](../../../../../../api-shared/types/event/type-aliases/Event.md)

##### atMs

`number`

#### Returns

`void`

### pasteAt

> **pasteAt**: (`slot`) => `void`

Pastes the clipboard at `slot` (or beside the original); no-op when empty.

#### Parameters

##### slot

[`PasteSlot`](../../paste/type-aliases/PasteSlot.md) \| `null`

#### Returns

`void`

### setActiveEvent

> **setActiveEvent**: `Dispatch`\<`SetStateAction`\<[`Event`](../../../../../../api-shared/types/event/type-aliases/Event.md) \| `null`\>\>
