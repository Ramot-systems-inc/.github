[**TypeDoc API**](../../../../index.md)

***

[TypeDoc API](../../../../index.md) / [api-shared/types/week-template](../index.md) / WeekTemplateEventDocument

# Type Alias: WeekTemplateEventDocument

> **WeekTemplateEventDocument** = [`DbEventDocument`](../../event/type-aliases/DbEventDocument.md) & `object`

Defined in: [ui/src/api-shared/types/week-template.ts:75](https://github.com/Ramot-systems-inc/Bluz/blob/03e15bdc9ef452c0710356f24d393463e6327b99/ui/src/api-shared/types/week-template.ts#L75)

A stored template event: a schedule event placed in the reference week.
Course ids belong to whichever iteration the template was saved from, so the
names are kept beside them; the names are what maps it onto any iteration.

## Type Declaration

### courseNames

> **courseNames**: `string`[]
