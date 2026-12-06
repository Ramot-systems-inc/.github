[**TypeDoc API**](../../../../../../../index.md)

***

[TypeDoc API](../../../../../../../index.md) / [app/api/calendar/snapshots/restore/route](../index.md) / POST

# Variable: POST

> `const` **POST**: (`request`, `context?`) => `Promise`\<`Response`\>

Defined in: [ui/src/app/api/calendar/snapshots/restore/route.ts:43](https://github.com/Ramot-systems-inc/Bluz/blob/dec51316c7096013cbb2c39bec3d45ad88ebd7ad/ui/src/app/api/calendar/snapshots/restore/route.ts#L43)

POST /api/calendar/snapshots/restore?id=<uuid>

Restores the calendar to the snapshot's captured state within the snapshot's
own date range: live events in that range are archived, the snapshot's
events are written back, and all connected clients are notified via
WebSocket broadcasts.

Body `{ eventIds }` restores only those events (see
`DbCalendarSnapshot.restore`); no body restores the whole snapshot.

## Parameters

### request

`Request`

### context?

`any`

## Returns

`Promise`\<`Response`\>
