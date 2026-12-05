[**TypeDoc API**](../../../../index.md)

***

[TypeDoc API](../../../../index.md) / [api-client/gantt/shuffles](../index.md) / apiApplyShuffles

# Function: apiApplyShuffles()

> **apiApplyShuffles**(`syllabusId`, `shuffles`, `descriptions?`, `renames?`): `Promise`\<[`ShuffleUsages`](../../../../api-shared/types/gantt/shuffles/type-aliases/ShuffleUsages.md)\>

Defined in: [ui/src/api-client/gantt/shuffles.ts:29](https://github.com/Ramot-systems-inc/Bluz/blob/a42e09613a592a44f64e725b03db997b5441cc54/ui/src/api-client/gantt/shuffles.ts#L29)

Replaces the syllabus' shuffle list, stripping every removed name off the
modules and events that carry it and rewriting renamed ones (#774).
Returns what was retagged. Omitting `descriptions` keeps the surviving
names' current descriptions.

## Parameters

### syllabusId

`string`

### shuffles

`string`[]

### descriptions?

[`ShuffleDescriptions`](../../../../api-shared/gantt/shuffle-names/type-aliases/ShuffleDescriptions.md)

### renames?

[`ShuffleRenames`](../../../../api-shared/gantt/shuffle-names/type-aliases/ShuffleRenames.md)

## Returns

`Promise`\<[`ShuffleUsages`](../../../../api-shared/types/gantt/shuffles/type-aliases/ShuffleUsages.md)\>
