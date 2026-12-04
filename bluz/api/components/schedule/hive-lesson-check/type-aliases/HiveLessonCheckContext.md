[**TypeDoc API**](../../../../index.md)

***

[TypeDoc API](../../../../index.md) / [components/schedule/hive-lesson-check](../index.md) / HiveLessonCheckContext

# Type Alias: HiveLessonCheckContext

> **HiveLessonCheckContext** = `object`

Defined in: [ui/src/components/schedule/hive-lesson-check.ts:26](https://github.com/Ramot-systems-inc/Bluz/blob/63296521214ae826e0ff098268bd95bd2448c9ff/ui/src/components/schedule/hive-lesson-check.ts#L26)

## Properties

### getLesson?

> `optional` **getLesson?**: (`id`) => [`HiveLesson`](../../../../api-shared/types/hive/type-aliases/HiveLesson.md) \| `undefined`

Defined in: [ui/src/components/schedule/hive-lesson-check.ts:28](https://github.com/Ramot-systems-inc/Bluz/blob/63296521214ae826e0ff098268bd95bd2448c9ff/ui/src/components/schedule/hive-lesson-check.ts#L28)

Hive's lessons; undefined while they load, so nothing is claimed missing.

#### Parameters

##### id

[`HiveLessonId`](../../../../api-shared/types/hive/type-aliases/HiveLessonId.md)

#### Returns

[`HiveLesson`](../../../../api-shared/types/hive/type-aliases/HiveLesson.md) \| `undefined`

***

### unmatchedCourses?

> `optional` **unmatchedCourses?**: (`courseIds`) => `string`[]

Defined in: [ui/src/components/schedule/hive-lesson-check.ts:33](https://github.com/Ramot-systems-inc/Bluz/blob/63296521214ae826e0ff098268bd95bd2448c9ff/ui/src/components/schedule/hive-lesson-check.ts#L33)

The given courses that reach no Hive group, by name; undefined while
Hive's groups load or are unreachable. See [unmatchedCoursesResolver](../functions/unmatchedCoursesResolver.md).

#### Parameters

##### courseIds

`string`[]

#### Returns

`string`[]
