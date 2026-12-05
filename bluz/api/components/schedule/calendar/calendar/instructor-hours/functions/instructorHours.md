[**TypeDoc API**](../../../../../../index.md)

***

[TypeDoc API](../../../../../../index.md) / [components/schedule/calendar/calendar/instructor-hours](../index.md) / instructorHours

# Function: instructorHours()

> **instructorHours**(`events`, `from`, `to`, `earlyBefore`): [`InstructorHours`](../type-aliases/InstructorHours.md)[]

Defined in: [ui/src/components/schedule/calendar/calendar/instructor-hours.ts:40](https://github.com/Ramot-systems-inc/Bluz/blob/a42e09613a592a44f64e725b03db997b5441cc54/ui/src/components/schedule/calendar/calendar/instructor-hours.ts#L40)

Each staff member's instructing and lecturing time inside `[from, to)`,
longest total first, plus how many days they start early. Lecturing is the
person's role whenever they are in `lecturers` (even when also an
instructor), and wins over a parallel instructing slot. Overlapping events
of one role count once — a double booking is still one hour of their time.
Parked events, unavailabilities, breaks and prayers are not teaching.

## Parameters

### events

readonly [`Event`](../../../../../../api-shared/types/event/type-aliases/Event.md)[]

### from

`number`

### to

`number`

### earlyBefore

`number`

Minutes after midnight; teaching that starts before it
       makes the day an early one.

## Returns

[`InstructorHours`](../type-aliases/InstructorHours.md)[]
