[**TypeDoc API**](../../../../index.md)

***

[TypeDoc API](../../../../index.md) / [components/base/HiveLessonSelect](../index.md) / HiveLessonSelectProps

# Type Alias: HiveLessonSelectProps

> **HiveLessonSelectProps** = `object` & `Omit`\<`FormControlProps`, `"onChange"`\>

Defined in: [ui/src/components/base/HiveLessonSelect.tsx:8](https://github.com/Ramot-systems-inc/Bluz/blob/03e15bdc9ef452c0710356f24d393463e6327b99/ui/src/components/base/HiveLessonSelect.tsx#L8)

## Type Declaration

### allowEmpty?

> `optional` **allowEmpty?**: `boolean`

Render a leading empty option so the user can clear the choice.

### autoSelectSole?

> `optional` **autoSelectSole?**: `boolean`

Pick the option automatically when it is the only one.

### emptyLabel?

> `optional` **emptyLabel?**: `string`

Label for the empty option.

### endAdornment?

> `optional` **endAdornment?**: `ReactNode`

Rendered inside the field, before the dropdown arrow.

### label?

> `optional` **label?**: `string`

Field label. Defaults to the Hebrew "שיעור".

### module?

> `optional` **module?**: `null` \| `number` \| `string`

Scope the options to a single module. When omitted, every lesson is
offered. Passing a module enables cascading module → lesson picking.

### onChange

> **onChange**: (`lessonId`) => `void`

Fired with the picked lesson id, or null when cleared.

#### Parameters

##### lessonId

[`HiveLessonId`](../../../../api-shared/types/hive/type-aliases/HiveLessonId.md) \| `null`

#### Returns

`void`

### value

> **value**: [`HiveLessonId`](../../../../api-shared/types/hive/type-aliases/HiveLessonId.md) \| `null`

Selected lesson id (controlled). Use null for no selection.
