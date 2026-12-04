[**TypeDoc API**](../../../../../../../index.md)

***

[TypeDoc API](../../../../../../../index.md) / [components/settings-dialog/tabs/global/common/FormCard](../index.md) / FormActions

# Type Alias: FormActions

> **FormActions** = `object`

Defined in: [ui/src/components/settings-dialog/tabs/global/common/FormCard.tsx:24](https://github.com/Ramot-systems-inc/Bluz/blob/63296521214ae826e0ff098268bd95bd2448c9ff/ui/src/components/settings-dialog/tabs/global/common/FormCard.tsx#L24)

What a tab may vary about its action row: the submit wording, a pending
flag, and extra buttons. The layout itself is not negotiable — that is the
point of the shared panel. Tabs used to hand-roll their own rows and ended
up with different button order, colors and cancel wording.

## Properties

### extraActions?

> `optional` **extraActions?**: `ReactNode`

Defined in: [ui/src/components/settings-dialog/tabs/global/common/FormCard.tsx:27](https://github.com/Ramot-systems-inc/Bluz/blob/63296521214ae826e0ff098268bd95bd2448c9ff/ui/src/components/settings-dialog/tabs/global/common/FormCard.tsx#L27)

***

### isSubmitting?

> `optional` **isSubmitting?**: `boolean`

Defined in: [ui/src/components/settings-dialog/tabs/global/common/FormCard.tsx:26](https://github.com/Ramot-systems-inc/Bluz/blob/63296521214ae826e0ff098268bd95bd2448c9ff/ui/src/components/settings-dialog/tabs/global/common/FormCard.tsx#L26)

***

### label

> **label**: `object`

Defined in: [ui/src/components/settings-dialog/tabs/global/common/FormCard.tsx:25](https://github.com/Ramot-systems-inc/Bluz/blob/63296521214ae826e0ff098268bd95bd2448c9ff/ui/src/components/settings-dialog/tabs/global/common/FormCard.tsx#L25)

#### creating

> **creating**: `string`

#### editing

> **editing**: `string`
