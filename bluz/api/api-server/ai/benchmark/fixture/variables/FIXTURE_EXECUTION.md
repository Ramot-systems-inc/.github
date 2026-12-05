[**TypeDoc API**](../../../../../index.md)

***

[TypeDoc API](../../../../../index.md) / [api-server/ai/benchmark/fixture](../index.md) / FIXTURE\_EXECUTION

# Variable: FIXTURE\_EXECUTION

> `const` **FIXTURE\_EXECUTION**: `object`

Defined in: [ui/src/api-server/ai/benchmark/fixture.ts:338](https://github.com/Ramot-systems-inc/Bluz/blob/a42e09613a592a44f64e725b03db997b5441cc54/ui/src/api-server/ai/benchmark/fixture.ts#L338)

The planned-vs-actual gap the benchmark expects the model to notice: the
networking module is planned for 8 hours and only 3 are on the schedule.

## Type Declaration

### curriculumId

> **curriculumId**: `string` = `FIXTURE_CURRICULUM_ID`

### events

> **events**: `object`

#### events.fx-mod-1

> **fx-mod-1**: `object`

#### events.fx-mod-1.actual

> **actual**: `number` = `12`

#### events.fx-mod-1.planned

> **planned**: `number` = `12`

#### events.fx-mod-1.title

> **title**: `string` = `"מתמטיקה בדידה"`

#### events.fx-mod-2

> **fx-mod-2**: `object`

#### events.fx-mod-2.actual

> **actual**: `number` = `3`

#### events.fx-mod-2.planned

> **planned**: `number` = `8`

#### events.fx-mod-2.title

> **title**: `string` = `"רשתות"`
