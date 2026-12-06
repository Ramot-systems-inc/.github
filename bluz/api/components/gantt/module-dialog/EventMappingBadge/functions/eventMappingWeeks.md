[**TypeDoc API**](../../../../../index.md)

***

[TypeDoc API](../../../../../index.md) / [components/gantt/module-dialog/EventMappingBadge](../index.md) / eventMappingWeeks

# Function: eventMappingWeeks()

> **eventMappingWeeks**(`eventId`, `mappings`, `days`, `weekNumbers`): [`EventMappingWeek`](../type-aliases/EventMappingWeek.md)[]

Defined in: [ui/src/components/gantt/module-dialog/EventMappingBadge.tsx:93](https://github.com/Ramot-systems-inc/Bluz/blob/dec51316c7096013cbb2c39bec3d45ad88ebd7ad/ui/src/components/gantt/module-dialog/EventMappingBadge.tsx#L93)

Where an event is allotted gantt time (#1065), by week. A mapping with 0
minutes keeps the event documented but out of the cut, so it does not count.

## Parameters

### eventId

`string`

The event.

### mappings

`Iterable`\<[`GanttCurriculumEventDayMapping`](../../../../../api-shared/types/gantt/models/curriculum-day-module-mapping/type-aliases/GanttCurriculumEventDayMapping.md)\>

Every mapping of the curriculum.

### days

`Record`\<[`GanttDayId`](../../../../../api-shared/types/gantt/models/day/type-aliases/GanttDayId.md), \{ `dayIndex`: [`GanttDayIndex`](../../../../../api-shared/types/gantt/models/day/enumerations/GanttDayIndex.md); `weekId`: [`GanttWeekId`](../../../../../api-shared/types/gantt/models/week/type-aliases/GanttWeekId.md); \} \| `undefined`\>

The curriculum's days, for their week and weekday.

### weekNumbers

`Record`\<[`GanttWeekId`](../../../../../api-shared/types/gantt/models/week/type-aliases/GanttWeekId.md), `number` \| `undefined`\>

Week number by week id.

## Returns

[`EventMappingWeek`](../type-aliases/EventMappingWeek.md)[]
