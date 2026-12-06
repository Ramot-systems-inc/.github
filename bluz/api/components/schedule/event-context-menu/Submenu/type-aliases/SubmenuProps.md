[**TypeDoc API**](../../../../../index.md)

***

[TypeDoc API](../../../../../index.md) / [components/schedule/event-context-menu/Submenu](../index.md) / SubmenuProps

# Type Alias: SubmenuProps

> **SubmenuProps** = `object` & `Omit`\<`MenuItemProps`, `"children"` \| `"onClick"`\>

Defined in: [ui/src/components/schedule/event-context-menu/Submenu.tsx:53](https://github.com/Ramot-systems-inc/Bluz/blob/dec51316c7096013cbb2c39bec3d45ad88ebd7ad/ui/src/components/schedule/event-context-menu/Submenu.tsx#L53)

Anything the parent `MenuList` injects into what it believes is a plain
menu item — `ref`, `tabIndex`, `autoFocus` — plus the submenu's own props.
Forwarding the injected set is what keeps the entry reachable by keyboard:
MenuList focuses items through the ref it hands down, and a component that
swallows it drops out of the arrow-key walk entirely.

## Type Declaration

### children

> **children**: `ReactNode`

Rendered inside the nested menu.

### icon

> **icon**: `ReactNode`

### label

> **label**: `string`
