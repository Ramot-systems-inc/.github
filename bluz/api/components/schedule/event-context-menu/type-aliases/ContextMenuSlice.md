[**TypeDoc API**](../../../../index.md)

***

[TypeDoc API](../../../../index.md) / [components/schedule/event-context-menu](../index.md) / ContextMenuSlice

# Type Alias: ContextMenuSlice

> **ContextMenuSlice** = (`event`, `headWorkingMs`) => `void`

Defined in: [ui/src/components/schedule/event-context-menu/index.tsx:86](https://github.com/Ramot-systems-inc/Bluz/blob/dec51316c7096013cbb2c39bec3d45ad88ebd7ad/ui/src/components/schedule/event-context-menu/index.tsx#L86)

Cuts one event in two after this much working time — breaks it steps over
don't count. Both pieces keep its fields (#657).

## Parameters

### event

[`Event`](../../../../api-shared/types/event/type-aliases/Event.md)

### headWorkingMs

`number`

## Returns

`void`
