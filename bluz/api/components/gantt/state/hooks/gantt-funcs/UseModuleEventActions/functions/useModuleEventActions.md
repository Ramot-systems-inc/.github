[**TypeDoc API**](../../../../../../../index.md)

***

[TypeDoc API](../../../../../../../index.md) / [components/gantt/state/hooks/gantt-funcs/UseModuleEventActions](../index.md) / useModuleEventActions

# Function: useModuleEventActions()

> **useModuleEventActions**(): `object`

Defined in: [ui/src/components/gantt/state/hooks/gantt-funcs/UseModuleEventActions.tsx:23](https://github.com/Ramot-systems-inc/Bluz/blob/63296521214ae826e0ff098268bd95bd2448c9ff/ui/src/components/gantt/state/hooks/gantt-funcs/UseModuleEventActions.tsx#L23)

## Returns

### applyEventShuffleGroup

> **applyEventShuffleGroup**: (`eventId`, `moduleId`, `shuffles`) => `Promise`\<[`ModuleEventDocument`](../../../../../../../api-client/gantt/module-event/type-aliases/ModuleEventDocument.md)[]\>

Makes the event's shuffle group cover exactly `shuffles`: one sibling
event per shuffle, so the same lesson can sit at a different time for
each of them (#699). Fewer than two shuffles ungroups the event.

#### Parameters

##### eventId

`string`

##### moduleId

`string`

##### shuffles

`string`[]

#### Returns

`Promise`\<[`ModuleEventDocument`](../../../../../../../api-client/gantt/module-event/type-aliases/ModuleEventDocument.md)[]\>

### createEvent

> **createEvent**: (`title`, `moduleId`, `type`, `minimumDuration`, `hiveSubjectId`, `hiveModuleId`, `hiveLessonId`, `orchestratorId`) => `Promise`\<`object` & [`BaseGantItem`](../../../../../../../api-shared/types/gantt/models/shared/type-aliases/BaseGantItem.md) & [`BaseDocument`](../../../../../../../api-client/gantt/base/type-aliases/BaseDocument.md)\>

#### Parameters

##### title

`string`

##### moduleId

`string`

##### type?

[`ModuleEventType`](../../../../../../../api-shared/types/gantt/models/event/enumerations/ModuleEventType.md) = `ModuleEventType.Lecture`

##### minimumDuration?

`number` = `0`

##### hiveSubjectId?

`number` \| `null` = `null`

##### hiveModuleId?

`number` \| `null` = `null`

##### hiveLessonId?

`number` \| `null` = `null`

##### orchestratorId?

`number` \| `null` = `null`

#### Returns

`Promise`\<`object` & [`BaseGantItem`](../../../../../../../api-shared/types/gantt/models/shared/type-aliases/BaseGantItem.md) & [`BaseDocument`](../../../../../../../api-client/gantt/base/type-aliases/BaseDocument.md)\>

### deleteEvent

> `readonly` **deleteEvent**: (`containerId`, `id`) => `Promise`\<`void`\> = `actions.remove`

#### Parameters

##### containerId

`string`

##### id

`string`

#### Returns

`Promise`\<`void`\>

### duplicateEvent

> **duplicateEvent**: (`eventId`, `moduleId`) => `Promise`\<[`ModuleEventDocument`](../../../../../../../api-client/gantt/module-event/type-aliases/ModuleEventDocument.md)\>

#### Parameters

##### eventId

`string`

##### moduleId

`string`

#### Returns

`Promise`\<[`ModuleEventDocument`](../../../../../../../api-client/gantt/module-event/type-aliases/ModuleEventDocument.md)\>

### linkEventToModule

> `readonly` **linkEventToModule**: (`containerId`, `id`) => `Promise`\<`object` & [`BaseGantItem`](../../../../../../../api-shared/types/gantt/models/shared/type-aliases/BaseGantItem.md) & [`BaseDocument`](../../../../../../../api-client/gantt/base/type-aliases/BaseDocument.md)\> = `actions.link`

#### Parameters

##### containerId

`string`

##### id

`string`

#### Returns

`Promise`\<`object` & [`BaseGantItem`](../../../../../../../api-shared/types/gantt/models/shared/type-aliases/BaseGantItem.md) & [`BaseDocument`](../../../../../../../api-client/gantt/base/type-aliases/BaseDocument.md)\>

### moveEvent

> **moveEvent**: (`eventId`, `fromModuleId`, `toModuleId`) => `Promise`\<`void`\>

#### Parameters

##### eventId

`string`

##### fromModuleId

`string`

##### toModuleId

`string`

#### Returns

`Promise`\<`void`\>

### unlinkEventFromModule

> `readonly` **unlinkEventFromModule**: (`containerId`, `id`) => `Promise`\<`void`\> = `actions.unlink`

#### Parameters

##### containerId

`string`

##### id

`string`

#### Returns

`Promise`\<`void`\>

### updateEvent

> `readonly` **updateEvent**: (`id`, `updates`) => `Promise`\<`object` & [`BaseGantItem`](../../../../../../../api-shared/types/gantt/models/shared/type-aliases/BaseGantItem.md) & [`BaseDocument`](../../../../../../../api-client/gantt/base/type-aliases/BaseDocument.md)\> = `actions.update`

#### Parameters

##### id

`string`

##### updates

`Partial`\<`TEntity`\>

#### Returns

`Promise`\<`object` & [`BaseGantItem`](../../../../../../../api-shared/types/gantt/models/shared/type-aliases/BaseGantItem.md) & [`BaseDocument`](../../../../../../../api-client/gantt/base/type-aliases/BaseDocument.md)\>
