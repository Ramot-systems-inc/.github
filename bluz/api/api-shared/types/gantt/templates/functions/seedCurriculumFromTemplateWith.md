[**TypeDoc API**](../../../../../index.md)

***

[TypeDoc API](../../../../../index.md) / [api-shared/types/gantt/templates](../index.md) / seedCurriculumFromTemplateWith

# Function: seedCurriculumFromTemplateWith()

> **seedCurriculumFromTemplateWith**(`curriculumId`, `template`, `ops`): `Promise`\<`void`\>

Defined in: [ui/src/api-shared/types/gantt/templates.ts:93](https://github.com/Ramot-systems-inc/Bluz/blob/a42e09613a592a44f64e725b03db997b5441cc54/ui/src/api-shared/types/gantt/templates.ts#L93)

Seeds a (blank) curriculum's weeks and per-day working minutes from a
template: exactly `template.weekCount` weeks, each day's
`totalWorkingMinutes` set from the resolved day-config. Only days whose
default differs from the template are written.

## Parameters

### curriculumId

`string`

### template

[`GanttCurriculumTemplate`](../type-aliases/GanttCurriculumTemplate.md)

### ops

[`TemplateSeedOps`](../type-aliases/TemplateSeedOps.md)

## Returns

`Promise`\<`void`\>
