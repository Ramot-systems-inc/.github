[**TypeDoc API**](../../../index.md)

***

[TypeDoc API](../../../index.md) / [api-shared/date-fixer](../index.md) / inplaceDateFixupToDate

# Function: inplaceDateFixupToDate()

> **inplaceDateFixupToDate**\<`T`\>(`item`, `fieldName`): `T`

Defined in: [ui/src/api-shared/date-fixer.ts:16](https://github.com/Ramot-systems-inc/Bluz/blob/a42e09613a592a44f64e725b03db997b5441cc54/ui/src/api-shared/date-fixer.ts#L16)

Server-side: mutates `item[fieldName]` into a native `Date` in place.

## Type Parameters

### T

`T`

## Parameters

### item

`T`

### fieldName

keyof `T` \| (keyof `T`)[]

## Returns

`T`
