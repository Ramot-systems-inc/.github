[**TypeDoc API**](../../../../index.md)

***

[TypeDoc API](../../../../index.md) / [api-server/gantt/db-module](../index.md) / DbModule

# Variable: DbModule

> `const` **DbModule**: `object`

Defined in: [ui/src/api-server/gantt/db-module.ts:161](https://github.com/Ramot-systems-inc/Bluz/blob/63296521214ae826e0ff098268bd95bd2448c9ff/ui/src/api-server/gantt/db-module.ts#L161)

## Type Declaration

### attachParentIds

> `readonly` **attachParentIds**: \<`TItem`\>(`items`) => `Promise`\<`TItem`[]\>

#### Type Parameters

##### TItem

`TItem` *extends* `object`

#### Parameters

##### items

`TItem`[]

#### Returns

`Promise`\<`TItem`[]\>

### createNewItem

> `readonly` **createNewItem**: (`payload`, `executor?`) => `Promise`\<[`GanttModule`](../../../../api-shared/types/gantt/models/module/type-aliases/GanttModule.md) \| [`ApiModule`](../../../../api-shared/types/gantt/api-layer/type-aliases/ApiModule.md)\>

Server-side widening of the shared `createNewItem` contract: the second
parameter enlists the create in a caller's transaction (#518). It stays
out of `BasicGantOperations` because that type is shared with the client
layer, which has no database handle to pass.

#### Parameters

##### payload

[`CreateGanttModulePayload`](../../../../api-shared/types/gantt/create-payloads/type-aliases/CreateGanttModulePayload.md)

##### executor?

[`GanttDbExecutor`](../../type-aliases/GanttDbExecutor.md)

#### Returns

`Promise`\<[`GanttModule`](../../../../api-shared/types/gantt/models/module/type-aliases/GanttModule.md) \| [`ApiModule`](../../../../api-shared/types/gantt/api-layer/type-aliases/ApiModule.md)\>

### createNewItems

> `readonly` **createNewItems**: (`payloads`, `executor?`) => `Promise`\<[`GanttModule`](../../../../api-shared/types/gantt/models/module/type-aliases/GanttModule.md)[]\>

Bulk `createNewItem`; returns the items in payload order.

#### Parameters

##### payloads

[`CreateGanttModulePayload`](../../../../api-shared/types/gantt/create-payloads/type-aliases/CreateGanttModulePayload.md)[]

##### executor?

[`GanttDbExecutor`](../../type-aliases/GanttDbExecutor.md)

#### Returns

`Promise`\<[`GanttModule`](../../../../api-shared/types/gantt/models/module/type-aliases/GanttModule.md)[]\>

### deleteItem

> `readonly` **deleteItem**: (`id`) => `Promise`\<`void`\>

#### Parameters

##### id

`string`

#### Returns

`Promise`\<`void`\>

### getItem

> `readonly` **getItem**: (`id`) => `Promise`\<[`ApiModule`](../../../../api-shared/types/gantt/api-layer/type-aliases/ApiModule.md)\> = `getFullModule`

#### Parameters

##### id

`string`

#### Returns

`Promise`\<[`ApiModule`](../../../../api-shared/types/gantt/api-layer/type-aliases/ApiModule.md)\>

### getMultipleItems

> `readonly` **getMultipleItems**: (`ids`) => `Promise`\<[`GanttModule`](../../../../api-shared/types/gantt/models/module/type-aliases/GanttModule.md)[]\>

#### Parameters

##### ids

`string`[]

#### Returns

`Promise`\<[`GanttModule`](../../../../api-shared/types/gantt/models/module/type-aliases/GanttModule.md)[]\>

### linkItem

> `readonly` **linkItem**: (`syllabusId`, `moduleId`) => `Promise`\<[`ApiModule`](../../../../api-shared/types/gantt/api-layer/type-aliases/ApiModule.md)\> = `addModuleToSyllabus`

#### Parameters

##### syllabusId

`string`

##### moduleId

`string`

#### Returns

`Promise`\<[`ApiModule`](../../../../api-shared/types/gantt/api-layer/type-aliases/ApiModule.md)\>

### listItems

> `readonly` **listItems**: (`withParents?`) => `Promise`\<`Record`\<`string`, `string`\> \| `Record`\<`string`, \{ `title`: `string`; \}\>\>

#### Parameters

##### withParents?

`boolean`

#### Returns

`Promise`\<`Record`\<`string`, `string`\> \| `Record`\<`string`, \{ `title`: `string`; \}\>\>

### reorderEvents

> **reorderEvents**: (`moduleId`, `eventIds`) => `Promise`\<`void`\>

#### Parameters

##### moduleId

`string`

##### eventIds

`string`[]

#### Returns

`Promise`\<`void`\>

### unlinkItem

> `readonly` **unlinkItem**: (`syllabusId`, `moduleId`) => `Promise`\<`void`\> = `removeModuleFromSyllabus`

#### Parameters

##### syllabusId

`string`

##### moduleId

`string`

#### Returns

`Promise`\<`void`\>

### updateItem

> `readonly` **updateItem**: (`id`, `updates`, `executor?`) => `Promise`\<[`GanttModule`](../../../../api-shared/types/gantt/models/module/type-aliases/GanttModule.md)\>

#### Parameters

##### id

`string`

##### updates

`Partial`\<`T`\>

##### executor?

[`GanttDbExecutor`](../../type-aliases/GanttDbExecutor.md)

#### Returns

`Promise`\<[`GanttModule`](../../../../api-shared/types/gantt/models/module/type-aliases/GanttModule.md)\>
