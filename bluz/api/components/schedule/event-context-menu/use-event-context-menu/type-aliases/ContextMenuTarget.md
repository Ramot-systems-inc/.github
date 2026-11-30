[**TypeDoc API**](../../../../../index.md)

***

[TypeDoc API](../../../../../index.md) / [components/schedule/event-context-menu/use-event-context-menu](../index.md) / ContextMenuTarget

# Type Alias: ContextMenuTarget

> **ContextMenuTarget** = `object`

Defined in: [ui/src/components/schedule/event-context-menu/use-event-context-menu.ts:7](https://github.com/Ramot-systems-inc/Bluz/blob/03e15bdc9ef452c0710356f24d393463e6327b99/ui/src/components/schedule/event-context-menu/use-event-context-menu.ts#L7)

## Properties

### eventIds

> **eventIds**: [`EventId`](../../../../../api-shared/types/event/type-aliases/EventId.md)[]

Defined in: [ui/src/components/schedule/event-context-menu/use-event-context-menu.ts:15](https://github.com/Ramot-systems-inc/Bluz/blob/03e15bdc9ef452c0710356f24d393463e6327b99/ui/src/components/schedule/event-context-menu/use-event-context-menu.ts#L15)

Ids only, never the events themselves: the menu re-resolves them against
live state on every render, so toggling a marker with the menu still open
redraws its own checkmark instead of showing a snapshot taken at open.

***

### position

> **position**: `object`

Defined in: [ui/src/components/schedule/event-context-menu/use-event-context-menu.ts:9](https://github.com/Ramot-systems-inc/Bluz/blob/03e15bdc9ef452c0710356f24d393463e6327b99/ui/src/components/schedule/event-context-menu/use-event-context-menu.ts#L9)

Viewport coordinates of the click that opened the menu.

#### left

> **left**: `number`

#### top

> **top**: `number`
