[**TypeDoc API**](../../../../index.md)

***

[TypeDoc API](../../../../index.md) / [api-shared/gantt/cut-constraints](../index.md) / ConstraintViolation

# Type Alias: ConstraintViolation

> **ConstraintViolation** = `object`

Defined in: [ui/src/api-shared/gantt/cut-constraints.ts:71](https://github.com/Ramot-systems-inc/Bluz/blob/a42e09613a592a44f64e725b03db997b5441cc54/ui/src/api-shared/gantt/cut-constraints.ts#L71)

A constraint that no legal placement can satisfy.

## Properties

### constraintId

> **constraintId**: `string`

Defined in: [ui/src/api-shared/gantt/cut-constraints.ts:76](https://github.com/Ramot-systems-inc/Bluz/blob/a42e09613a592a44f64e725b03db997b5441cc54/ui/src/api-shared/gantt/cut-constraints.ts#L76)

***

### eventId

> **eventId**: `string`

Defined in: [ui/src/api-shared/gantt/cut-constraints.ts:75](https://github.com/Ramot-systems-inc/Bluz/blob/a42e09613a592a44f64e725b03db997b5441cc54/ui/src/api-shared/gantt/cut-constraints.ts#L75)

The event whose placement breaks the constraint.

***

### kind

> **kind**: `"relational"` \| `"temporal"`

Defined in: [ui/src/api-shared/gantt/cut-constraints.ts:77](https://github.com/Ramot-systems-inc/Bluz/blob/a42e09613a592a44f64e725b03db997b5441cc54/ui/src/api-shared/gantt/cut-constraints.ts#L77)

***

### ownerId

> **ownerId**: `string`

Defined in: [ui/src/api-shared/gantt/cut-constraints.ts:72](https://github.com/Ramot-systems-inc/Bluz/blob/a42e09613a592a44f64e725b03db997b5441cc54/ui/src/api-shared/gantt/cut-constraints.ts#L72)

***

### ownerTitle

> **ownerTitle**: `string`

Defined in: [ui/src/api-shared/gantt/cut-constraints.ts:73](https://github.com/Ramot-systems-inc/Bluz/blob/a42e09613a592a44f64e725b03db997b5441cc54/ui/src/api-shared/gantt/cut-constraints.ts#L73)

***

### reason

> **reason**: `string`

Defined in: [ui/src/api-shared/gantt/cut-constraints.ts:79](https://github.com/Ramot-systems-inc/Bluz/blob/a42e09613a592a44f64e725b03db997b5441cc54/ui/src/api-shared/gantt/cut-constraints.ts#L79)

Hebrew explanation of what could not be satisfied.
