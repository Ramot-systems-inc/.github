[**TypeDoc API**](../../../../../index.md)

***

[TypeDoc API](../../../../../index.md) / [components/schedule/event-dialog/room-reservation](../index.md) / reservationPayloadsFor

# Function: reservationPayloadsFor()

> **reservationPayloadsFor**(`event`, `reserver`): [`ApiReservationCreatePayload`](../../../../../api-shared/types/reservation/type-aliases/ApiReservationCreatePayload.md)[]

Defined in: [ui/src/components/schedule/event-dialog/room-reservation.ts:88](https://github.com/Ramot-systems-inc/Bluz/blob/dec51316c7096013cbb2c39bec3d45ad88ebd7ad/ui/src/components/schedule/event-dialog/room-reservation.ts#L88)

The reservations a שיריון כיתה dialog makes: one per picked room, all over
the dialog's times. Call only once `reservationBlockedReason` is "".

## Parameters

### event

[`ReservationEventFields`](../type-aliases/ReservationEventFields.md)

### reserver

[`ReserverDetails`](../../ReserverField/type-aliases/ReserverDetails.md)

## Returns

[`ApiReservationCreatePayload`](../../../../../api-shared/types/reservation/type-aliases/ApiReservationCreatePayload.md)[]
