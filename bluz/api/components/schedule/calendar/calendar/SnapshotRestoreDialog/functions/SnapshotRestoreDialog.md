[**TypeDoc API**](../../../../../../index.md)

***

[TypeDoc API](../../../../../../index.md) / [components/schedule/calendar/calendar/SnapshotRestoreDialog](../index.md) / SnapshotRestoreDialog

# Function: SnapshotRestoreDialog()

> **SnapshotRestoreDialog**(`__namedParameters`): `Element`

Defined in: [ui/src/components/schedule/calendar/calendar/SnapshotRestoreDialog.tsx:61](https://github.com/Ramot-systems-inc/Bluz/blob/a42e09613a592a44f64e725b03db997b5441cc54/ui/src/components/schedule/calendar/calendar/SnapshotRestoreDialog.tsx#L61)

Picks which of a snapshot's differences to restore: every event the
snapshot and the live schedule disagree on, each with what a restore does
to it. Starts from the calendar's selection when it has one, else from all.

## Parameters

### \_\_namedParameters

#### iterationId

`string` \| `undefined`

#### onClose

() => `void`

#### onRestored

() => `void`

#### preselected

`ReadonlySet`\<`string`\>

The calendar's multi-selection; empty ⇒ everything starts checked.

#### view

[`SnapshotView`](../../../calendar-provider/CalendarContext/type-aliases/SnapshotView.md)

## Returns

`Element`
