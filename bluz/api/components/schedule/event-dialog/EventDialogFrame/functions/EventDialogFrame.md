[**TypeDoc API**](../../../../../index.md)

***

[TypeDoc API](../../../../../index.md) / [components/schedule/event-dialog/EventDialogFrame](../index.md) / EventDialogFrame

# Function: EventDialogFrame()

> **EventDialogFrame**(`__namedParameters`): `Element`

Defined in: [ui/src/components/schedule/event-dialog/EventDialogFrame.tsx:32](https://github.com/Ramot-systems-inc/Bluz/blob/dec51316c7096013cbb2c39bec3d45ad88ebd7ad/ui/src/components/schedule/event-dialog/EventDialogFrame.tsx#L32)

The shell every schedule-item dialog shares — events and room reservations
alike — so both read and behave the same: a bold title over the day it
falls on, one scrolling column of fields, and מחיקה / ביטול / שמירה at the
bottom with the reason שמירה is off shown on it.

## Parameters

### \_\_namedParameters

#### children

`ReactNode`

#### deleteDisabled?

`boolean` = `false`

#### onCancel

() => `void`

ביטול: an explicit discard.

#### onDelete?

() => `void`

Omitted for an unsaved item: there is nothing to delete yet (§5.6).

#### onRequestClose

() => `void`

Esc or a click outside: the caller may ask before discarding edits.

#### onSubmit

() => `void`

#### open

`boolean`

#### saveBlockedReason

`string`

Why שמירה is off; "" when it may be pressed.

#### saveLabel?

`string` = `"שמירה"`

#### saving?

`boolean` = `false`

#### startTime?

`Dayjs`

Shown under the title as its weekday and date.

#### title

`string`

#### titleExtras?

`ReactNode`

Links and menus beside the date line.

#### transitionSlotProps?

`SlotComponentProps`\<`ElementType`\<`any`, keyof IntrinsicElements\>, `TransitionProps` & `DialogTransitionSlotPropsOverrides`, `DialogOwnerState`\>

## Returns

`Element`
