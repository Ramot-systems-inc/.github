[**TypeDoc API**](../../../../../index.md)

***

[TypeDoc API](../../../../../index.md) / [api-server/db-event](../../../index.md) / [DbEvent](../index.md) / create

# Variable: create

> `const` **create**: (`eventData`, `options?`, `controller`, `iterationId?`, `origin`) => `Promise`\<[`DbEventDocument`](../../../../../api-shared/types/event/type-aliases/DbEventDocument.md)\> = `createDbEvent`

Defined in: [ui/src/api-server/db-event.ts:811](https://github.com/Ramot-systems-inc/Bluz/blob/03e15bdc9ef452c0710356f24d393463e6327b99/ui/src/api-server/db-event.ts#L811)

Inserts a new calendar event into the MongoDB collection.
Triggers a real-time WebSocket broadcast to notify clients of the new event.

## Parameters

### eventData

[`DbEventDocument`](../../../../../api-shared/types/event/type-aliases/DbEventDocument.md)

The document payload sent by the client. Must contain a valid `id` UUID.

### options?

`FindOptions`

MongoDB FindOptions.

### controller?

[`DatabaseController`](../../../../mongo-db-controller/classes/DatabaseController.md) = `databaseController`

### iterationId?

`string`

### origin?

[`EventWriteOrigin`](../../../../db-event-history/type-aliases/EventWriteOrigin.md) = `UNKNOWN_ORIGIN`

## Returns

`Promise`\<[`DbEventDocument`](../../../../../api-shared/types/event/type-aliases/DbEventDocument.md)\>

The fixed, created DbEventDocument.

## Throws

ClientApiError if the event ID is missing.

## Example

```typescript
const newEvent = await DbEvent.create(eventPayload);
```
