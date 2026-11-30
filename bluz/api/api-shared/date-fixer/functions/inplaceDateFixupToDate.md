[**TypeDoc API**](../../../index.md)

***

[TypeDoc API](../../../index.md) / [api-shared/date-fixer](../index.md) / inplaceDateFixupToDate

# Function: inplaceDateFixupToDate()

> **inplaceDateFixupToDate**\<`T`\>(`item`, `fieldName`): `T`

Defined in: [ui/src/api-shared/date-fixer.ts:16](https://github.com/Ramot-systems-inc/Bluz/blob/03e15bdc9ef452c0710356f24d393463e6327b99/ui/src/api-shared/date-fixer.ts#L16)

Server-side: mutates `item[fieldName]` into a native `Date` in place.

## Type Parameters

### T

`T`

## Parameters

### item

`T`

### fieldName

keyof `T` \| keyof `T`[]

## Returns

`T`
