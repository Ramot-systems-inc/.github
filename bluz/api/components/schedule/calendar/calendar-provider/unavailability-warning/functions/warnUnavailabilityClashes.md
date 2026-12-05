[**TypeDoc API**](../../../../../../index.md)

***

[TypeDoc API](../../../../../../index.md) / [components/schedule/calendar/calendar-provider/unavailability-warning](../index.md) / warnUnavailabilityClashes

# Function: warnUnavailabilityClashes()

> **warnUnavailabilityClashes**(`saved`, `events`, `personName`): `void`

Defined in: [ui/src/components/schedule/calendar/calendar-provider/unavailability-warning.ts:16](https://github.com/Ramot-systems-inc/Bluz/blob/a42e09613a592a44f64e725b03db997b5441cc54/ui/src/components/schedule/calendar/calendar-provider/unavailability-warning.ts#L16)

Warns, one snackbar per person, when a save books someone in parallel to
their own unavailability (אי זמינות) — or marks someone unavailable over
what they are already booked in. Like the instructor double-booking
warning, it flags and never blocks. Clashes the saved events already had
stay quiet.

## Parameters

### saved

readonly [`Event`](../../../../../../api-shared/types/event/type-aliases/Event.md)[]

The events as written.

### events

readonly [`Event`](../../../../../../api-shared/types/event/type-aliases/Event.md)[]

The events in state before the write.

### personName

(`id`) => `string` \| `undefined`

Display name of a staff member, by Hive id.

## Returns

`void`
