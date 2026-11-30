[**TypeDoc API**](../../../../../index.md)

***

[TypeDoc API](../../../../../index.md) / [components/gantt/curriculum-view/gantt-time-utils](../index.md) / computeEventDaySpans

# Function: computeEventDaySpans()

> **computeEventDaySpans**(`__namedParameters`): `Record`\<`string`, [`EventDaySpan`](../type-aliases/EventDaySpan.md)\>

Defined in: [ui/src/components/gantt/curriculum-view/gantt-time-utils.ts:288](https://github.com/Ramot-systems-inc/Bluz/blob/03e15bdc9ef452c0710356f24d393463e6327b99/ui/src/components/gantt/curriculum-view/gantt-time-utils.ts#L288)

Computes, per mapped event, the days it occupies: one per mapping, in
timeline order, each taking that mapping's allotted minutes. Events never
overflow onto later days here — an over-full day shows as over capacity;
spreading hours is the cut's job. With `load`, each placement is recorded.

## Parameters

### \_\_namedParameters

#### linearDays

`string`[]

#### load?

[`DayHeadroom`](../type-aliases/DayHeadroom.md)

#### mappings

`Record`\<`string`, [`GanttCurriculumEventDayMapping`](../../../../../api-shared/types/gantt/models/curriculum-day-module-mapping/type-aliases/GanttCurriculumEventDayMapping.md)\>

#### state

[`NormalizedStore`](../../../../../api-client/gantt/drizzle-normalize/type-aliases/NormalizedStore.md)

## Returns

`Record`\<`string`, [`EventDaySpan`](../type-aliases/EventDaySpan.md)\>
