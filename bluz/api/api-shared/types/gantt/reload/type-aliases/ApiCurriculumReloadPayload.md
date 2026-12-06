[**TypeDoc API**](../../../../../index.md)

***

[TypeDoc API](../../../../../index.md) / [api-shared/types/gantt/reload](../index.md) / ApiCurriculumReloadPayload

# Type Alias: ApiCurriculumReloadPayload

> **ApiCurriculumReloadPayload** = `object`

Defined in: [ui/src/api-shared/types/gantt/reload.ts:84](https://github.com/Ramot-systems-inc/Bluz/blob/dec51316c7096013cbb2c39bec3d45ad88ebd7ad/ui/src/api-shared/types/gantt/reload.ts#L84)

## Properties

### dryRun?

> `optional` **dryRun?**: `boolean`

Defined in: [ui/src/api-shared/types/gantt/reload.ts:86](https://github.com/Ramot-systems-inc/Bluz/blob/dec51316c7096013cbb2c39bec3d45ad88ebd7ad/ui/src/api-shared/types/gantt/reload.ts#L86)

Compute the diff and write nothing.

***

### force?

> `optional` **force?**: `boolean`

Defined in: [ui/src/api-shared/types/gantt/reload.ts:93](https://github.com/Ramot-systems-inc/Bluz/blob/dec51316c7096013cbb2c39bec3d45ad88ebd7ad/ui/src/api-shared/types/gantt/reload.ts#L93)

Plan around unmapped events / unsatisfied recurrences, as with the cut.

***

### overrideEventIds?

> `optional` **overrideEventIds?**: `string`[]

Defined in: [ui/src/api-shared/types/gantt/reload.ts:91](https://github.com/Ramot-systems-inc/Bluz/blob/dec51316c7096013cbb2c39bec3d45ad88ebd7ad/ui/src/api-shared/types/gantt/reload.ts#L91)

Manually-edited events the user chose to overwrite anyway. Their
conflicts are applied instead of skipped.

***

### parkNonTemplate?

> `optional` **parkNonTemplate?**: `boolean`

Defined in: [ui/src/api-shared/types/gantt/reload.ts:110](https://github.com/Ramot-systems-inc/Bluz/blob/dec51316c7096013cbb2c39bec3d45ad88ebd7ad/ui/src/api-shared/types/gantt/reload.ts#L110)

Place only what the template places and park the rest, or (false)
auto-place it. Omitted ⇒ whether an event is parked is left as is.

***

### templateId?

> `optional` **templateId?**: `string`

Defined in: [ui/src/api-shared/types/gantt/reload.ts:105](https://github.com/Ramot-systems-inc/Bluz/blob/dec51316c7096013cbb2c39bec3d45ad88ebd7ad/ui/src/api-shared/types/gantt/reload.ts#L105)

Re-plan the reloaded weeks under this week template instead of the one
each was cut with (#997). Omitted ⇒ every week keeps its own template.

***

### weekId?

> `optional` **weekId?**: `string`

Defined in: [ui/src/api-shared/types/gantt/reload.ts:95](https://github.com/Ramot-systems-inc/Bluz/blob/dec51316c7096013cbb2c39bec3d45ad88ebd7ad/ui/src/api-shared/types/gantt/reload.ts#L95)

Reload only this timeline week; omitted ⇒ the whole curriculum.

***

### weekStarts?

> `optional` **weekStarts?**: `string`[]

Defined in: [ui/src/api-shared/types/gantt/reload.ts:100](https://github.com/Ramot-systems-inc/Bluz/blob/dec51316c7096013cbb2c39bec3d45ad88ebd7ad/ui/src/api-shared/types/gantt/reload.ts#L100)

Reload only the weeks starting on these Sundays (`YYYY-MM-DD`): a
from–to range picked in the reload dialog (#1070). Omitted ⇒ no limit.
