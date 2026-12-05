[**TypeDoc API**](../../../../../../index.md)

***

[TypeDoc API](../../../../../../index.md) / [components/schedule/calendar/instructor-dnd/InstructorDndProvider](../index.md) / InstructorDndProvider

# Function: InstructorDndProvider()

> **InstructorDndProvider**(`props`): `Element`

Defined in: [ui/src/components/schedule/calendar/instructor-dnd/InstructorDndProvider.tsx:103](https://github.com/Ramot-systems-inc/Bluz/blob/a42e09613a592a44f64e725b03db997b5441cc54/ui/src/components/schedule/calendar/instructor-dnd/InstructorDndProvider.tsx#L103)

Layers a

## Parameters

### props

`InstructorDndProviderProps`

Events in state plus the shared batched save callback.

## Returns

`Element`

The provider element wrapping the calendar subtree.

## Dnd-kit

drag context over the calendar so instructors can be
assigned by dropping them onto an event and unassigned by dragging their chip
out of it. react-big-calendar's own DnD addon keeps owning event *movement*:
the two never collide because every dnd-kit drag source stops pointer
propagation, and drop targets only register refs.
