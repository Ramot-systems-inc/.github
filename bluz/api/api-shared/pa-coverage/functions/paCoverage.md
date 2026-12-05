[**TypeDoc API**](../../../index.md)

***

[TypeDoc API](../../../index.md) / [api-shared/pa-coverage](../index.md) / paCoverage

# Function: paCoverage()

> **paCoverage**\<`E`\>(`instructorId`): [`PaCoverage`](../type-aliases/PaCoverage.md) \| `null`

Defined in: [ui/src/api-shared/pa-coverage.ts:74](https://github.com/Ramot-systems-inc/Bluz/blob/a42e09613a592a44f64e725b03db997b5441cc54/ui/src/api-shared/pa-coverage.ts#L74)

## Type Parameters

### E

`E` *extends* [`PaCoverageEvent`](../type-aliases/PaCoverageEvent.md)

## Parameters

### instructorId

The instructor.

#### attendees

(`event`) => `number`[]

#### events

readonly `E`[]

#### from

`number`

#### instructorId

`number`

#### studentIds

`ReadonlySet`\<`number`\>

#### talkMs

`number`

#### to

`number`

## Returns

[`PaCoverage`](../type-aliases/PaCoverage.md) \| `null`

The coverage, or null when the instructor has no students.
