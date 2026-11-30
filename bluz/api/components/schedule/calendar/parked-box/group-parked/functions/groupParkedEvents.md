[**TypeDoc API**](../../../../../../index.md)

***

[TypeDoc API](../../../../../../index.md) / [components/schedule/calendar/parked-box/group-parked](../index.md) / groupParkedEvents

# Function: groupParkedEvents()

> **groupParkedEvents**(`events`, `rank`, `nameOf`): [`ParkedGroup`](../type-aliases/ParkedGroup.md)[]

Defined in: [ui/src/components/schedule/calendar/parked-box/group-parked.ts:20](https://github.com/Ramot-systems-inc/Bluz/blob/03e15bdc9ef452c0710356f24d393463e6327b99/ui/src/components/schedule/calendar/parked-box/group-parked.ts#L20)

Groups parked events by subject (#981). Groups follow the subjects' order
in the gantt; subjects the gantt doesn't rank come after, by name, and
events without a subject come last. Inside a group, events keep the order
they had on the schedule.

## Parameters

### events

readonly [`Event`](../../../../../../api-shared/types/event/type-aliases/Event.md)[]

### rank

`ReadonlyMap`\<`number`, `number`\>

Subject id → position in the gantt.

### nameOf

(`subjectId`) => `string` \| `undefined`

Subject display name, when known.

## Returns

[`ParkedGroup`](../type-aliases/ParkedGroup.md)[]
