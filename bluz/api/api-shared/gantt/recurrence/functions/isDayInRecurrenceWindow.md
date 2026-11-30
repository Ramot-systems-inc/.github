[**TypeDoc API**](../../../../index.md)

***

[TypeDoc API](../../../../index.md) / [api-shared/gantt/recurrence](../index.md) / isDayInRecurrenceWindow

# Function: isDayInRecurrenceWindow()

> **isDayInRecurrenceWindow**(`dayId`, `__namedParameters`): `boolean`

Defined in: [ui/src/api-shared/gantt/recurrence.ts:49](https://github.com/Ramot-systems-inc/Bluz/blob/03e15bdc9ef452c0710356f24d393463e6327b99/ui/src/api-shared/gantt/recurrence.ts#L49)

Whether a timeline day falls inside an event's configured recurrence window
(#468). A missing bound is open-ended, and a day whose date cannot be
resolved is let through rather than silently dropped — the window is a
restriction on top of the echo, not a second source of truth for it.
Dates are "YYYY-MM-DD", so lexicographic comparison is chronological.

## Parameters

### dayId

`string`

### \_\_namedParameters

[`RecurrenceWindow`](../type-aliases/RecurrenceWindow.md)

## Returns

`boolean`
