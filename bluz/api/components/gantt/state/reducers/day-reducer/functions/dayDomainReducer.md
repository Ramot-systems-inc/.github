[**TypeDoc API**](../../../../../../index.md)

***

[TypeDoc API](../../../../../../index.md) / [components/gantt/state/reducers/day-reducer](../index.md) / dayDomainReducer

# Function: dayDomainReducer()

> **dayDomainReducer**(`state`, `action`): [`NormalizedStore`](../../../../../../api-client/gantt/drizzle-normalize/type-aliases/NormalizedStore.md)

Defined in: [ui/src/components/gantt/state/reducers/day-reducer.ts:5](https://github.com/Ramot-systems-inc/Bluz/blob/03e15bdc9ef452c0710356f24d393463e6327b99/ui/src/components/gantt/state/reducers/day-reducer.ts#L5)

## Parameters

### state

[`NormalizedStore`](../../../../../../api-client/gantt/drizzle-normalize/type-aliases/NormalizedStore.md)

### action

\{ `payload`: \{ `day`: `object` & [`BaseGantItem`](../../../../../../api-shared/types/gantt/models/shared/type-aliases/BaseGantItem.md) & `object`; \}; `type`: `"ADD_DAY"`; \} \| \{ `payload`: \{ `dayId`: `string`; \}; `type`: `"REMOVE_DAY"`; \} \| \{ `payload`: \{ `id`: `string`; `updates`: `Partial`\<[`GanttDay`](../../../../../../api-shared/types/gantt/models/day/type-aliases/GanttDay.md)\>; \}; `type`: `"UPDATE_DAY"`; \}

## Returns

[`NormalizedStore`](../../../../../../api-client/gantt/drizzle-normalize/type-aliases/NormalizedStore.md)
