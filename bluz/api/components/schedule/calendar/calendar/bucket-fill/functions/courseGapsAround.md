[**TypeDoc API**](../../../../../../index.md)

***

[TypeDoc API](../../../../../../index.md) / [components/schedule/calendar/calendar/bucket-fill](../index.md) / courseGapsAround

# Function: courseGapsAround()

> **courseGapsAround**(`at`, `obstacles`, `window`, `filteredCourses`, `courses`): [`SlotGap`](../type-aliases/SlotGap.md)[]

Defined in: [ui/src/components/schedule/calendar/calendar/bucket-fill.ts:52](https://github.com/Ramot-systems-inc/Bluz/blob/dec51316c7096013cbb2c39bec3d45ad88ebd7ad/ui/src/components/schedule/calendar/calendar/bucket-fill.ts#L52)

The gap fill under the calendar's course filter (#1063). With no course
filtered, one course-less run, as before. With courses filtered, one run
per filtered course, each bounded only by what is drawn for that course:
its events (ancestors and shuffles included, as the filter matches them)
plus course-less events, which apply to every course.

## Parameters

### at

`number`

Epoch ms the fill starts from.

### obstacles

[`CourseObstacle`](../type-aliases/CourseObstacle.md)[]

What is drawn in the column, already narrowed by the filters.

### window

[`Interval`](../../../../../../api-shared/interval-layout/type-aliases/Interval.md)

The column's visible bounds.

### filteredCourses

`string`[]

The course filter, as picked.

### courses

`Pick`\<[`Course`](../../../../../../api-shared/types/course/type-aliases/Course.md), `"id"` \| `"description"` \| `"parentId"`\>[]

Every course, to expand each pick like the filter does.

## Returns

[`SlotGap`](../type-aliases/SlotGap.md)[]
