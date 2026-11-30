[**TypeDoc API**](../../../../../../index.md)

***

[TypeDoc API](../../../../../../index.md) / [components/settings-dialog/tabs/global/common](../index.md) / SettingsTabProps

# Type Alias: SettingsTabProps\<TEntity, FormCardProps, ListCardProps\>

> **SettingsTabProps**\<`TEntity`, `FormCardProps`, `ListCardProps`\> = `object`

Defined in: [ui/src/components/settings-dialog/tabs/global/common/index.tsx:35](https://github.com/Ramot-systems-inc/Bluz/blob/03e15bdc9ef452c0710356f24d393463e6327b99/ui/src/components/settings-dialog/tabs/global/common/index.tsx#L35)

## Type Parameters

### TEntity

`TEntity`

### FormCardProps

`FormCardProps` *extends* `Omit`\<[`FormCardBaseProps`](../FormCard/type-aliases/FormCardBaseProps.md)\<`TEntity`\>, `"selectedEntity"`\>

### ListCardProps

`ListCardProps` *extends* `Omit`\<[`ReadOnlyListCardBaseProps`](ReadOnlyListCardBaseProps.md)\<`TEntity`\>, `"selectedEntity"`\> = `Omit`\<[`ListCardBaseProps`](ListCardBaseProps.md)\<`TEntity`\>, `"selectedEntity"`\>

## Properties

### FormCard

> **FormCard**: [`FormCard`](FormCard.md)\<`TEntity`, `FormCardProps`\>

Defined in: [ui/src/components/settings-dialog/tabs/global/common/index.tsx:41](https://github.com/Ramot-systems-inc/Bluz/blob/03e15bdc9ef452c0710356f24d393463e6327b99/ui/src/components/settings-dialog/tabs/global/common/index.tsx#L41)

***

### formCardProps

> **formCardProps**: `FormCardProps`

Defined in: [ui/src/components/settings-dialog/tabs/global/common/index.tsx:44](https://github.com/Ramot-systems-inc/Bluz/blob/03e15bdc9ef452c0710356f24d393463e6327b99/ui/src/components/settings-dialog/tabs/global/common/index.tsx#L44)

***

### ListCard

> **ListCard**: [`ListCard`](ListCard.md)\<`TEntity`, `ListCardProps`\>

Defined in: [ui/src/components/settings-dialog/tabs/global/common/index.tsx:40](https://github.com/Ramot-systems-inc/Bluz/blob/03e15bdc9ef452c0710356f24d393463e6327b99/ui/src/components/settings-dialog/tabs/global/common/index.tsx#L40)

***

### listCardProps

> **listCardProps**: `ListCardProps`

Defined in: [ui/src/components/settings-dialog/tabs/global/common/index.tsx:43](https://github.com/Ramot-systems-inc/Bluz/blob/03e15bdc9ef452c0710356f24d393463e6327b99/ui/src/components/settings-dialog/tabs/global/common/index.tsx#L43)

***

### selectedEntity

> **selectedEntity**: `null` \| `TEntity`

Defined in: [ui/src/components/settings-dialog/tabs/global/common/index.tsx:42](https://github.com/Ramot-systems-inc/Bluz/blob/03e15bdc9ef452c0710356f24d393463e6327b99/ui/src/components/settings-dialog/tabs/global/common/index.tsx#L42)
