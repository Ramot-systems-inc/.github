[**TypeDoc API**](../../../../../index.md)

***

[TypeDoc API](../../../../../index.md) / [components/schedule/event-context-menu/actions](../index.md) / withInstructorMembership

# Function: withInstructorMembership()

> **withInstructorMembership**(`event`, `instructorId`, `member`): [`Event`](../../../../../api-shared/types/event/type-aliases/Event.md)

Defined in: [ui/src/components/schedule/event-context-menu/actions.ts:121](https://github.com/Ramot-systems-inc/Bluz/blob/03e15bdc9ef452c0710356f24d393463e6327b99/ui/src/components/schedule/event-context-menu/actions.ts#L121)

Adds or removes one instructor (מבזר) from an event, leaving the rest of
its roster alone. A removed instructor leaves `lecturers` too, so a lecture
cannot keep naming them. Other lecturers stay: one dropped straight into
the lecturer list is not an instructor, and lost it on any toggle.

## Parameters

### event

[`Event`](../../../../../api-shared/types/event/type-aliases/Event.md)

The event to change.

### instructorId

`number`

The instructor being toggled.

### member

`boolean`

Whether the event should end up staffed by them.

## Returns

[`Event`](../../../../../api-shared/types/event/type-aliases/Event.md)

The updated event.
