[**TypeDoc API**](../../../../../../../index.md)

***

[TypeDoc API](../../../../../../../index.md) / [components/settings-dialog/tabs/global/course-settings/course-moves](../index.md) / moveTargets

# Function: moveTargets()

> **moveTargets**(`courses`, `course`, `searchQuery?`): [`CourseOption`](../../../../../../base/course-options/type-aliases/CourseOption.md)[]

Defined in: [ui/src/components/settings-dialog/tabs/global/course-settings/course-moves.ts:33](https://github.com/Ramot-systems-inc/Bluz/blob/03e15bdc9ef452c0710356f24d393463e6327b99/ui/src/components/settings-dialog/tabs/global/course-settings/course-moves.ts#L33)

Where `course` can move to, as course-tree rows: every course except the
course itself, its descendants (which would make a cycle) and its current
parent (a no-op). A search keeps matches plus their ancestors.

## Parameters

### courses

readonly [`Course`](../../../../../../../api-shared/types/course/type-aliases/Course.md)[]

### course

[`Course`](../../../../../../../api-shared/types/course/type-aliases/Course.md)

### searchQuery?

`string` = `""`

## Returns

[`CourseOption`](../../../../../../base/course-options/type-aliases/CourseOption.md)[]
