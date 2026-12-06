[**TypeDoc API**](../../../../index.md)

***

[TypeDoc API](../../../../index.md) / [api-server/gantt/import-tree](../index.md) / importRow

# Function: importRow()

> **importRow**(`table`, `source`, `typeName`, `id`, `now`): `Record`\<`string`, `unknown`\>

Defined in: [ui/src/api-server/gantt/import-tree.ts:53](https://github.com/Ramot-systems-inc/Bluz/blob/dec51316c7096013cbb2c39bec3d45ad88ebd7ad/ui/src/api-server/gantt/import-tree.ts#L53)

Builds an insert row for an exported entity: every real column of the
target table is carried over (recurrence, shuffles, lecturers, room
requirements, …), relational/junction fields (`s2m`, `m2e`) are
dropped by the column filter, enums are validated (bad value → 400), and the
server-owned id/timestamps are replaced.

## Parameters

### table

`PgTableWithColumns`\<`any`\>

### source

`unknown`

### typeName

`string`

### id

`string`

### now

`Date`

## Returns

`Record`\<`string`, `unknown`\>
