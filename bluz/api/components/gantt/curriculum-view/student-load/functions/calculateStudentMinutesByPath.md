[**TypeDoc API**](../../../../../index.md)

***

[TypeDoc API](../../../../../index.md) / [components/gantt/curriculum-view/student-load](../index.md) / calculateStudentMinutesByPath

# Function: calculateStudentMinutesByPath()

> **calculateStudentMinutesByPath**(`__namedParameters`): `object`[]

Defined in: [ui/src/components/gantt/curriculum-view/student-load.ts:589](https://github.com/Ramot-systems-inc/Bluz/blob/a42e09613a592a44f64e725b03db997b5441cc54/ui/src/components/gantt/curriculum-view/student-load.ts#L589)

The time each kind of student spends in the given syllabuses' events: per
path, each syllabus at its longest shuffle plus the course-limited events
on that path. Recurring events count per occurrence when `occurrenceCtx` is
given. `include` narrows the events counted (a module, the placed
events…) without changing who the students are.

## Parameters

### \_\_namedParameters

#### courses

[`Course`](../../../../../api-shared/types/course/type-aliases/Course.md)[]

#### include?

(`eventId`, `moduleId`) => `boolean`

#### occurrenceCtx?

[`RecurrenceOccurrenceContext`](../../../utils/type-aliases/RecurrenceOccurrenceContext.md)

#### state

[`NormalizedStore`](../../../../../api-client/gantt/drizzle-normalize/type-aliases/NormalizedStore.md)

#### syllabusIds

`string`[]

## Returns

`object`[]
