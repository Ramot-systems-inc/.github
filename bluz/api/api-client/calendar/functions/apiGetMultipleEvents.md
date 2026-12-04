[**TypeDoc API**](../../../index.md)

***

[TypeDoc API](../../../index.md) / [api-client/calendar](../index.md) / apiGetMultipleEvents

# Function: apiGetMultipleEvents()

> **apiGetMultipleEvents**(`eventIds`, `iterationId?`): `Promise`\<`Partial`\<`Record`\<`string`, [`Event`](../../../api-shared/types/event/type-aliases/Event.md)\>\>\>

Defined in: [ui/src/api-client/calendar.ts:58](https://github.com/Ramot-systems-inc/Bluz/blob/63296521214ae826e0ff098268bd95bd2448c9ff/ui/src/api-client/calendar.ts#L58)

Fetches several events by id in one round-trip. The route
(`app/api/event/route.ts`) filters out malformed ids and silently omits
ids it can't find, so the response can carry fewer keys than
`eventIds` — the return type is `Partial<...>` precisely so every
caller has to handle a missing id instead of the old `Record<EventId,
Event>` signature promising a complete map it couldn't guarantee.

## Parameters

### eventIds

`string`[]

### iterationId?

`string`

## Returns

`Promise`\<`Partial`\<`Record`\<`string`, [`Event`](../../../api-shared/types/event/type-aliases/Event.md)\>\>\>
