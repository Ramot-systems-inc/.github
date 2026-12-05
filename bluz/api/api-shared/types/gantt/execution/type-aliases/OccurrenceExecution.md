[**TypeDoc API**](../../../../../index.md)

***

[TypeDoc API](../../../../../index.md) / [api-shared/types/gantt/execution](../index.md) / OccurrenceExecution

# Type Alias: OccurrenceExecution

> **OccurrenceExecution** = `object`

Defined in: [ui/src/api-shared/types/gantt/execution.ts:33](https://github.com/Ramot-systems-inc/Bluz/blob/a42e09613a592a44f64e725b03db997b5441cc54/ui/src/api-shared/types/gantt/execution.ts#L33)

## Properties

### actual

> **actual**: [`ActualOccurrenceExecution`](ActualOccurrenceExecution.md) \| `null`

Defined in: [ui/src/api-shared/types/gantt/execution.ts:43](https://github.com/Ramot-systems-inc/Bluz/blob/a42e09613a592a44f64e725b03db997b5441cc54/ui/src/api-shared/types/gantt/execution.ts#L43)

null ⇒ the generated schedule event was deleted/archived.

***

### drifted

> **drifted**: `boolean`

Defined in: [ui/src/api-shared/types/gantt/execution.ts:49](https://github.com/Ramot-systems-inc/Bluz/blob/a42e09613a592a44f64e725b03db997b5441cc54/ui/src/api-shared/types/gantt/execution.ts#L49)

The occurrence's week (Sunday–Saturday, app timezone) has different
planned and actual total minutes, or its actual instructors differ
from the plan (#1066). Moving it within the week is not drift.

***

### occurrenceDate

> **occurrenceDate**: `string`

Defined in: [ui/src/api-shared/types/gantt/execution.ts:35](https://github.com/Ramot-systems-inc/Bluz/blob/a42e09613a592a44f64e725b03db997b5441cc54/ui/src/api-shared/types/gantt/execution.ts#L35)

Planned occurrence date (yyyy-MM-dd) — the join key with the schedule.

***

### planned

> **planned**: `null` \| [`PlannedOccurrenceExecution`](PlannedOccurrenceExecution.md)

Defined in: [ui/src/api-shared/types/gantt/execution.ts:41](https://github.com/Ramot-systems-inc/Bluz/blob/a42e09613a592a44f64e725b03db997b5441cc54/ui/src/api-shared/types/gantt/execution.ts#L41)

Planned attributes; null for orphaned actual events whose planned
occurrence no longer exists in the current plan (gantt edited post-cut),
and for the extra pieces of a split occurrence.
