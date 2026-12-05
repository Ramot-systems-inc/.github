[**TypeDoc API**](../../../../index.md)

***

[TypeDoc API](../../../../index.md) / [components/app-commands/use-schedule-event-commands](../index.md) / useScheduleEventCommands

# Function: useScheduleEventCommands()

> **useScheduleEventCommands**(`__namedParameters`): `void`

Defined in: [ui/src/components/app-commands/use-schedule-event-commands.tsx:24](https://github.com/Ramot-systems-inc/Bluz/blob/a42e09613a592a44f64e725b03db997b5441cc54/ui/src/components/app-commands/use-schedule-event-commands.tsx#L24)

Entity lane over the events currently loaded on the schedule page — the
palette equivalent of scrolling the calendar to find one. Scoped to
whatever range the calendar has fetched (`startDate`/`endDate`), so it
only ever lists what's actually on screen.

Contributed by the schedule page only — the calendar owns the loaded event
list, and there is no equivalent surface on the gantt page.

## Parameters

### \_\_namedParameters

[`ScheduleEventCommandActions`](../type-aliases/ScheduleEventCommandActions.md)

## Returns

`void`
