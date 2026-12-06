[**TypeDoc API**](../../../../../index.md)

***

[TypeDoc API](../../../../../index.md) / [api-server/ai/tools/list-row](../index.md) / hasPeople

# Function: hasPeople()

> **hasPeople**(`event`): `boolean`

Defined in: [ui/src/api-server/ai/tools/list-row.ts:43](https://github.com/Ramot-systems-inc/Bluz/blob/dec51316c7096013cbb2c39bec3d45ad88ebd7ad/ui/src/api-server/ai/tools/list-row.ts#L43)

Drops events without an instructor or lecturer, for `withPeople`.

## Parameters

### event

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

## Returns

`boolean`
