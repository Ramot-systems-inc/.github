[**TypeDoc API**](../../../../../index.md)

***

[TypeDoc API](../../../../../index.md) / [components/gantt/curriculum-fab/CurriculumActionItems](../index.md) / GanttCreationDeletionCallbackProps

# Type Alias: GanttCreationDeletionCallbackProps

> **GanttCreationDeletionCallbackProps** = `object`

Defined in: [ui/src/components/gantt/curriculum-fab/CurriculumActionItems.tsx:24](https://github.com/Ramot-systems-inc/Bluz/blob/63296521214ae826e0ff098268bd95bd2448c9ff/ui/src/components/gantt/curriculum-fab/CurriculumActionItems.tsx#L24)

## Properties

### onCreate?

> `optional` **onCreate?**: (`newCurriculum`) => `void`

Defined in: [ui/src/components/gantt/curriculum-fab/CurriculumActionItems.tsx:25](https://github.com/Ramot-systems-inc/Bluz/blob/63296521214ae826e0ff098268bd95bd2448c9ff/ui/src/components/gantt/curriculum-fab/CurriculumActionItems.tsx#L25)

#### Parameters

##### newCurriculum

[`GanttCurriculumDocument`](../../../../../api-client/gantt/curriculum/type-aliases/GanttCurriculumDocument.md)

#### Returns

`void`

***

### onDelete?

> `optional` **onDelete?**: (`deletedCurriculumId`) => `void`

Defined in: [ui/src/components/gantt/curriculum-fab/CurriculumActionItems.tsx:26](https://github.com/Ramot-systems-inc/Bluz/blob/63296521214ae826e0ff098268bd95bd2448c9ff/ui/src/components/gantt/curriculum-fab/CurriculumActionItems.tsx#L26)

#### Parameters

##### deletedCurriculumId

[`GanttCurriculumId`](../../../../../api-shared/types/gantt/models/curriculum/type-aliases/GanttCurriculumId.md)

#### Returns

`void`
