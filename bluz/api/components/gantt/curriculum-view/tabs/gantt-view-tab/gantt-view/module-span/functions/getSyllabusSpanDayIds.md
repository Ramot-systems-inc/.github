[**TypeDoc API**](../../../../../../../../index.md)

***

[TypeDoc API](../../../../../../../../index.md) / [components/gantt/curriculum-view/tabs/gantt-view-tab/gantt-view/module-span](../index.md) / getSyllabusSpanDayIds

# Function: getSyllabusSpanDayIds()

> **getSyllabusSpanDayIds**(`__namedParameters`): `Set`\<`string`\>

Defined in: [ui/src/components/gantt/curriculum-view/tabs/gantt-view-tab/gantt-view/module-span.ts:72](https://github.com/Ramot-systems-inc/Bluz/blob/a42e09613a592a44f64e725b03db997b5441cc54/ui/src/components/gantt/curriculum-view/tabs/gantt-view-tab/gantt-view/module-span.ts#L72)

Every day a syllabus band covers: the union of its modules' blocks, so the
band never stops short of a module bar inside it.

## Parameters

### \_\_namedParameters

`Omit`\<`ModuleSpanInput`, `"eventIds"` \| `"moduleDayIds"`\> & `object`

## Returns

`Set`\<`string`\>
