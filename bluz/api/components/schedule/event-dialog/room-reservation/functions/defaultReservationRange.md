[**TypeDoc API**](../../../../../index.md)

***

[TypeDoc API](../../../../../index.md) / [components/schedule/event-dialog/room-reservation](../index.md) / defaultReservationRange

# Function: defaultReservationRange()

> **defaultReservationRange**(`day?`): `Required`\<`Pick`\<[`ReservationEventFields`](../type-aliases/ReservationEventFields.md), `"endTime"` \| `"startTime"`\>\>

Defined in: [ui/src/components/schedule/event-dialog/room-reservation.ts:40](https://github.com/Ramot-systems-inc/Bluz/blob/dec51316c7096013cbb2c39bec3d45ad88ebd7ad/ui/src/components/schedule/event-dialog/room-reservation.ts#L40)

A new reservation's range: on `day` (default today), the next whole hour, one hour long.

## Parameters

### day?

`Dayjs`

## Returns

`Required`\<`Pick`\<[`ReservationEventFields`](../type-aliases/ReservationEventFields.md), `"endTime"` \| `"startTime"`\>\>
