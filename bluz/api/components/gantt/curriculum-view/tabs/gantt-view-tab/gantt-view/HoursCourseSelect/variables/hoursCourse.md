[**TypeDoc API**](../../../../../../../../index.md)

***

[TypeDoc API](../../../../../../../../index.md) / [components/gantt/curriculum-view/tabs/gantt-view-tab/gantt-view/HoursCourseSelect](../index.md) / hoursCourse

# Variable: hoursCourse

> `const` **hoursCourse**: `object`

Defined in: [ui/src/components/gantt/curriculum-view/tabs/gantt-view-tab/gantt-view/HoursCourseSelect.tsx:14](https://github.com/Ramot-systems-inc/Bluz/blob/03e15bdc9ef452c0710356f24d393463e6327b99/ui/src/components/gantt/curriculum-view/tabs/gantt-view-tab/gantt-view/HoursCourseSelect.tsx#L14)

Whose time the gantt's scheduled-hours totals count (#899): one course's
students, or (null) whichever course is busiest. Shared by the grid and the
timeline, and remembered per viewer.

## Type Declaration

### get

> **get**: () => `string` \| `null`

#### Returns

`string` \| `null`

### set

> **set**: (`next`) => `void`

#### Parameters

##### next

`string` \| `null`

#### Returns

`void`

### use

> **use**: () => `string` \| `null`

#### Returns

`string` \| `null`
