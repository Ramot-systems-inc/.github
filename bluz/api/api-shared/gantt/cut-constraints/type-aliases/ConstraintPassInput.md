[**TypeDoc API**](../../../../index.md)

***

[TypeDoc API](../../../../index.md) / [api-shared/gantt/cut-constraints](../index.md) / ConstraintPassInput

# Type Alias: ConstraintPassInput

> **ConstraintPassInput** = `object`

Defined in: [ui/src/api-shared/gantt/cut-constraints.ts:82](https://github.com/Ramot-systems-inc/Bluz/blob/a42e09613a592a44f64e725b03db997b5441cc54/ui/src/api-shared/gantt/cut-constraints.ts#L82)

## Properties

### days

> **days**: `Record`\<`string`, [`ConstraintDayInfo`](ConstraintDayInfo.md)\>

Defined in: [ui/src/api-shared/gantt/cut-constraints.ts:84](https://github.com/Ramot-systems-inc/Bluz/blob/a42e09613a592a44f64e725b03db997b5441cc54/ui/src/api-shared/gantt/cut-constraints.ts#L84)

***

### entities

> **entities**: [`ConstraintEntity`](ConstraintEntity.md)[]

Defined in: [ui/src/api-shared/gantt/cut-constraints.ts:86](https://github.com/Ramot-systems-inc/Bluz/blob/a42e09613a592a44f64e725b03db997b5441cc54/ui/src/api-shared/gantt/cut-constraints.ts#L86)

Constraints owned by events and modules, indexed by owner id.

***

### eventIdsByModule

> **eventIdsByModule**: `Record`\<`string`, `string`[]\>

Defined in: [ui/src/api-shared/gantt/cut-constraints.ts:88](https://github.com/Ramot-systems-inc/Bluz/blob/a42e09613a592a44f64e725b03db997b5441cc54/ui/src/api-shared/gantt/cut-constraints.ts#L88)

Module id → the event ids it contains, for module-level constraints.

***

### placements

> **placements**: [`ConstraintPlacement`](ConstraintPlacement.md)[]

Defined in: [ui/src/api-shared/gantt/cut-constraints.ts:83](https://github.com/Ramot-systems-inc/Bluz/blob/a42e09613a592a44f64e725b03db997b5441cc54/ui/src/api-shared/gantt/cut-constraints.ts#L83)

***

### titleByEventId

> **titleByEventId**: `Record`\<`string`, `string`\>

Defined in: [ui/src/api-shared/gantt/cut-constraints.ts:90](https://github.com/Ramot-systems-inc/Bluz/blob/a42e09613a592a44f64e725b03db997b5441cc54/ui/src/api-shared/gantt/cut-constraints.ts#L90)

Display titles for events, used in violation messages.
