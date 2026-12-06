[**TypeDoc API**](../../../../../index.md)

***

[TypeDoc API](../../../../../index.md) / [components/base/dnd/drag-over-store](../index.md) / NodeSlot

# Type Alias: NodeSlot

> **NodeSlot** = `object`

Defined in: [ui/src/components/base/dnd/drag-over-store.tsx:132](https://github.com/Ramot-systems-inc/Bluz/blob/dec51316c7096013cbb2c39bec3d45ad88ebd7ad/ui/src/components/base/dnd/drag-over-store.tsx#L132)

Hands the element a ref lands on to a dnd-kit registration rendered
elsewhere: `setNode` is the ref, and `connect` is how a
[DroppableRegistration](../functions/DroppableRegistration.md) (or a handle-only `DraggableBox`) receives
the element, now and whenever it changes.

## Properties

### connect

> **connect**: (`attach`) => () => `void`

Defined in: [ui/src/components/base/dnd/drag-over-store.tsx:134](https://github.com/Ramot-systems-inc/Bluz/blob/dec51316c7096013cbb2c39bec3d45ad88ebd7ad/ui/src/components/base/dnd/drag-over-store.tsx#L134)

#### Parameters

##### attach

(`node`) => `void`

#### Returns

() => `void`

***

### setNode

> **setNode**: `RefCallback`\<`HTMLElement`\>

Defined in: [ui/src/components/base/dnd/drag-over-store.tsx:133](https://github.com/Ramot-systems-inc/Bluz/blob/dec51316c7096013cbb2c39bec3d45ad88ebd7ad/ui/src/components/base/dnd/drag-over-store.tsx#L133)
