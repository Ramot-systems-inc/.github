[**TypeDoc API**](../../../../../index.md)

***

[TypeDoc API](../../../../../index.md) / [components/gantt/cut-dialog/CutWeekSelect](../index.md) / reloadWeekScope

# Function: reloadWeekScope()

> **reloadWeekScope**(`weeks`, `fromWeekId`, `toWeekId`): `Pick`\<[`ApiCurriculumReloadPayload`](../../../../../api-shared/types/gantt/reload/type-aliases/ApiCurriculumReloadPayload.md), `"weekId"` \| `"weekStarts"`\>

Defined in: [ui/src/components/gantt/cut-dialog/CutWeekSelect.tsx:28](https://github.com/Ramot-systems-inc/Bluz/blob/a42e09613a592a44f64e725b03db997b5441cc54/ui/src/components/gantt/cut-dialog/CutWeekSelect.tsx#L28)

The reload's scope for a from–to pick (#1070). No from week ⇒ the whole
gantt; no to week (or the same one) ⇒ that single week; else every week
from one to the other, by their Sundays.

## Parameters

### weeks

[`ApiCutWeek`](../../../../../api-shared/types/gantt/cut/type-aliases/ApiCutWeek.md)[]

### fromWeekId

`string`

### toWeekId

`string`

## Returns

`Pick`\<[`ApiCurriculumReloadPayload`](../../../../../api-shared/types/gantt/reload/type-aliases/ApiCurriculumReloadPayload.md), `"weekId"` \| `"weekStarts"`\>
