[**TypeDoc API**](../../../../../index.md)

***

[TypeDoc API](../../../../../index.md) / [components/schedule/event-dialog/gantt-link-candidates](../index.md) / ganttLinkCandidates

# Function: ganttLinkCandidates()

> **ganttLinkCandidates**(`curriculum`, `event`): [`GanttLinkCandidate`](../type-aliases/GanttLinkCandidate.md)[]

Defined in: [ui/src/components/schedule/event-dialog/gantt-link-candidates.ts:24](https://github.com/Ramot-systems-inc/Bluz/blob/a42e09613a592a44f64e725b03db997b5441cc54/ui/src/components/schedule/event-dialog/gantt-link-candidates.ts#L24)

Every event of the linked curriculum, in gantt order, scored against the
schedule event's Hive lesson (3), module (2) or subject (1) so the likely
match can be offered first.

## Parameters

### curriculum

`Pick`\<[`ApiCurriculum`](../../../../../api-shared/types/gantt/api-layer/type-aliases/ApiCurriculum.md), `"c2s"`\>

### event

`Pick`\<`Partial`\<[`Event`](../../../../../api-shared/types/event/type-aliases/Event.md)\>, `"hiveLesson"` \| `"hiveModule"` \| `"subject"`\>

## Returns

[`GanttLinkCandidate`](../type-aliases/GanttLinkCandidate.md)[]
