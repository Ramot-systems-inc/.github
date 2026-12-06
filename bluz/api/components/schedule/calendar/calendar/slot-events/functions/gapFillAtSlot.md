[**TypeDoc API**](../../../../../../index.md)

***

[TypeDoc API](../../../../../../index.md) / [components/schedule/calendar/calendar/slot-events](../index.md) / gapFillAtSlot

# Function: gapFillAtSlot()

> **gapFillAtSlot**(`slot`, `gap`, `subjectId`, `courses?`): `Partial`\<[`Event`](../../../../../../api-shared/types/event/type-aliases/Event.md)\>

Defined in: [ui/src/components/schedule/calendar/calendar/slot-events.ts:43](https://github.com/Ramot-systems-inc/Bluz/blob/dec51316c7096013cbb2c39bec3d45ad88ebd7ad/ui/src/components/schedule/calendar/calendar/slot-events.ts#L43)

A general ע"ע covering the empty run around the slot (see
`emptyRunAround`), in the slot's room column.

## Parameters

### slot

[`PasteSlot`](../../paste/type-aliases/PasteSlot.md)

### gap

[`Interval`](../../../../../../api-shared/interval-layout/type-aliases/Interval.md)

### subjectId

`number`

The "כללי" Hive subject.

### courses?

`string`[] = `[]`

The filtered course it is for (#1063); none without a filter.

## Returns

`Partial`\<[`Event`](../../../../../../api-shared/types/event/type-aliases/Event.md)\>
