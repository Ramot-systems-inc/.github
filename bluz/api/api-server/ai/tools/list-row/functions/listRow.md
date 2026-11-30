[**TypeDoc API**](../../../../../index.md)

***

[TypeDoc API](../../../../../index.md) / [api-server/ai/tools/list-row](../index.md) / listRow

# Function: listRow()

> **listRow**(`summary`, `fields`): `Partial`\<[`AiEventSummary`](../../calendar/type-aliases/AiEventSummary.md)\>

Defined in: [ui/src/api-server/ai/tools/list-row.ts:51](https://github.com/Ramot-systems-inc/Bluz/blob/03e15bdc9ef452c0710356f24d393463e6327b99/ui/src/api-server/ai/tools/list-row.ts#L51)

One list row: the base columns plus the requested extras, minus empty
values. A week of meals would otherwise repeat the same `[]` and `false`
per row and crowd the real rows out of the result cap.

## Parameters

### summary

#### color

`string` \| `null` = `...`

#### courses

`string`[] = `event.courses`

#### endTime

`string` = `...`

#### fake

`boolean` = `...`

#### hidden

`boolean` = `event.hidden`

#### id

`string` = `event.id`

#### instructors

`number`[] = `event.instructors`

#### lecturers

[`PersonId`](../../../../../api-shared/types/event/type-aliases/PersonId.md)[] \| `undefined` = `event.lecturers`

#### locked

`boolean` = `event.locked`

#### name

`string` = `event.name`

#### notes

`string` = `event.notes`

#### rooms

[`ResolvableRoom`](../../../../../api-shared/types/room/type-aliases/ResolvableRoom.md)[] = `event.rooms`

#### startTime

`string` = `...`

#### type

[`EventType`](../../../../../api-shared/types/event/enumerations/EventType.md) = `event.type`

### fields

(`"type"` \| `"instructors"` \| `"lecturers"` \| `"courses"` \| `"rooms"` \| `"notes"` \| `"locked"` \| `"hidden"` \| `"color"` \| `"fake"`)[]

## Returns

`Partial`\<[`AiEventSummary`](../../calendar/type-aliases/AiEventSummary.md)\>
