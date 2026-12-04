[**TypeDoc API**](../../../../../index.md)

***

[TypeDoc API](../../../../../index.md) / [components/schedule/event-dialog/room-reservation](../index.md) / saveReservationForm

# Function: saveReservationForm()

> **saveReservationForm**(`event`, `reserver`, `__namedParameters?`): `Promise`\<`void`\>

Defined in: [ui/src/components/schedule/event-dialog/room-reservation.ts:113](https://github.com/Ramot-systems-inc/Bluz/blob/63296521214ae826e0ff098268bd95bd2448c9ff/ui/src/components/schedule/event-dialog/room-reservation.ts#L113)

Saves a reservation form. New: one reservation per picked room. Editing
(`editingId`): the reservation is moved to the first picked room, and any
further room gets a reservation of its own — the same "one per room" a new
one makes, since a reservation holds a single room. Sequential, so a
refused overlap stops at the room it refers to.

## Parameters

### event

[`ReservationEventFields`](../type-aliases/ReservationEventFields.md)

### reserver

[`ReserverDetails`](../../ReserverField/type-aliases/ReserverDetails.md)

### \_\_namedParameters?

#### editingId?

`string`

#### iterationId?

`string`

## Returns

`Promise`\<`void`\>
