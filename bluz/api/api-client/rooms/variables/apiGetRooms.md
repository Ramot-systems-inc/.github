[**TypeDoc API**](../../../index.md)

***

[TypeDoc API](../../../index.md) / [api-client/rooms](../index.md) / apiGetRooms

# Variable: apiGetRooms

> `const` **apiGetRooms**: `ClientApiGetRooms`

Defined in: [ui/src/api-client/rooms.ts:46](https://github.com/Ramot-systems-inc/Bluz/blob/03e15bdc9ef452c0710356f24d393463e6327b99/ui/src/api-client/rooms.ts#L46)

Rooms come from the iteration's own database, merged with its Hive
instance. A past iteration answers from the frozen snapshot, and that
response is cached for a week (see `archivedIterationCacheControl`).
