[**TypeDoc API**](../../../index.md)

***

[TypeDoc API](../../../index.md) / [api-shared/date-fixer](../index.md) / inplaceDateFixupToDate

# Function: inplaceDateFixupToDate()

> **inplaceDateFixupToDate**\<`T`\>(`item`, `fieldName`): `T`

Defined in: [ui/src/api-shared/date-fixer.ts:16](https://github.com/Ramot-systems-inc/Bluz/blob/63296521214ae826e0ff098268bd95bd2448c9ff/ui/src/api-shared/date-fixer.ts#L16)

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
