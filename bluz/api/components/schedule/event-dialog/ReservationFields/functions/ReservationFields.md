[**TypeDoc API**](../../../../../index.md)

***

[TypeDoc API](../../../../../index.md) / [components/schedule/event-dialog/ReservationFields](../index.md) / ReservationFields

# Function: ReservationFields()

> **ReservationFields**(`__namedParameters`): `Element`

Defined in: [ui/src/components/schedule/event-dialog/ReservationFields.tsx:32](https://github.com/Ramot-systems-inc/Bluz/blob/dec51316c7096013cbb2c39bec3d45ad88ebd7ad/ui/src/components/schedule/event-dialog/ReservationFields.tsx#L32)

A room reservation's fields, laid out in the event dialog's own order so
the two read alike: who (where an event has its name) beside the date and
times, then notes, then the type and rooms (where an event classifies
itself). Shared by the event dialog's שיריון כיתה mode and the
reservation dialog.

## Parameters

### \_\_namedParameters

#### event

`Partial`\<[`Event`](../../../../../api-shared/types/event/type-aliases/Event.md)\>

#### onReserverChange

(`update`) => `void`

#### onReservingChange?

(`reserving`) => `void`

Shows the type picker, to switch back to an event. Omitted for a saved
reservation: it never turns into an event.

#### onUpdate

(`u`) => `void`

#### reserver

[`ReserverDetails`](../../ReserverField/type-aliases/ReserverDetails.md)

## Returns

`Element`
