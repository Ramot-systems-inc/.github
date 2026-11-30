[**TypeDoc API**](../../../../../../index.md)

***

[TypeDoc API](../../../../../../index.md) / [api-shared/types/gantt/models/constraint](../index.md) / getConstraintsByEvent

# Function: getConstraintsByEvent()

> **getConstraintsByEvent**(`constraints`, `eventIdsByModule`): `Record`\<`string`, [`GanttConstraint`](../type-aliases/GanttConstraint.md)[]\>

Defined in: [ui/src/api-shared/types/gantt/models/constraint.ts:126](https://github.com/Ramot-systems-inc/Bluz/blob/03e15bdc9ef452c0710356f24d393463e6327b99/ui/src/api-shared/types/gantt/models/constraint.ts#L126)

Every constraint that binds each event: its own plus those of every module
containing it. Events don't carry their constraints in the curriculum
payload, and a module's day constraint applies to all its events, so
recurrence echoing must resolve them here rather than read `event.constraints`.

## Parameters

### constraints

`Iterable`\<[`GanttConstraint`](../type-aliases/GanttConstraint.md) \| `undefined`\>

### eventIdsByModule

`Record`\<`string`, `ReadonlyArray`\<`string`\> \| `undefined`\>

## Returns

`Record`\<`string`, [`GanttConstraint`](../type-aliases/GanttConstraint.md)[]\>
