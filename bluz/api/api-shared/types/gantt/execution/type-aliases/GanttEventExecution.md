[**TypeDoc API**](../../../../../index.md)

***

[TypeDoc API](../../../../../index.md) / [api-shared/types/gantt/execution](../index.md) / GanttEventExecution

# Type Alias: GanttEventExecution

> **GanttEventExecution** = `object`

Defined in: [ui/src/api-shared/types/gantt/execution.ts:52](https://github.com/Ramot-systems-inc/Bluz/blob/dec51316c7096013cbb2c39bec3d45ad88ebd7ad/ui/src/api-shared/types/gantt/execution.ts#L52)

## Properties

### drifted

> **drifted**: `boolean`

Defined in: [ui/src/api-shared/types/gantt/execution.ts:63](https://github.com/Ramot-systems-inc/Bluz/blob/dec51316c7096013cbb2c39bec3d45ad88ebd7ad/ui/src/api-shared/types/gantt/execution.ts#L63)

True when any occurrence drifted.

***

### ganttEventId

> **ganttEventId**: [`GanttEventId`](../../models/shared/type-aliases/GanttEventId.md)

Defined in: [ui/src/api-shared/types/gantt/execution.ts:53](https://github.com/Ramot-systems-inc/Bluz/blob/dec51316c7096013cbb2c39bec3d45ad88ebd7ad/ui/src/api-shared/types/gantt/execution.ts#L53)

***

### occurrences

> **occurrences**: [`OccurrenceExecution`](OccurrenceExecution.md)[]

Defined in: [ui/src/api-shared/types/gantt/execution.ts:54](https://github.com/Ramot-systems-inc/Bluz/blob/dec51316c7096013cbb2c39bec3d45ad88ebd7ad/ui/src/api-shared/types/gantt/execution.ts#L54)

***

### totals

> **totals**: `object`

Defined in: [ui/src/api-shared/types/gantt/execution.ts:56](https://github.com/Ramot-systems-inc/Bluz/blob/dec51316c7096013cbb2c39bec3d45ad88ebd7ad/ui/src/api-shared/types/gantt/execution.ts#L56)

Aggregates, mainly useful for recurring events.

#### actualMinutes

> **actualMinutes**: `number`

#### occurrencesActual

> **occurrencesActual**: `number`

#### occurrencesPlanned

> **occurrencesPlanned**: `number`

#### plannedMinutes

> **plannedMinutes**: `number`
