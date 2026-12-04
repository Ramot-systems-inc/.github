[**TypeDoc API**](../../../../index.md)

***

[TypeDoc API](../../../../index.md) / [components/theme/ThemeProvider](../index.md) / ThemeContextState

# Type Alias: ThemeContextState

> **ThemeContextState** = `object`

Defined in: [ui/src/components/theme/ThemeProvider.tsx:54](https://github.com/Ramot-systems-inc/Bluz/blob/63296521214ae826e0ff098268bd95bd2448c9ff/ui/src/components/theme/ThemeProvider.tsx#L54)

## Properties

### accent

> **accent**: [`Accent`](Accent.md)

Defined in: [ui/src/components/theme/ThemeProvider.tsx:57](https://github.com/Ramot-systems-inc/Bluz/blob/63296521214ae826e0ff098268bd95bd2448c9ff/ui/src/components/theme/ThemeProvider.tsx#L57)

***

### resolvedTheme

> **resolvedTheme**: [`Brightness`](Brightness.md)

Defined in: [ui/src/components/theme/ThemeProvider.tsx:56](https://github.com/Ramot-systems-inc/Bluz/blob/63296521214ae826e0ff098268bd95bd2448c9ff/ui/src/components/theme/ThemeProvider.tsx#L56)

Brightness only: pink is light, pink-dark is dark.

***

### setAccent

> **setAccent**: (`accent`) => `void`

Defined in: [ui/src/components/theme/ThemeProvider.tsx:63](https://github.com/Ramot-systems-inc/Bluz/blob/63296521214ae826e0ff098268bd95bd2448c9ff/ui/src/components/theme/ThemeProvider.tsx#L63)

Switches brand/pink and keeps the current brightness.

#### Parameters

##### accent

[`Accent`](Accent.md)

#### Returns

`void`

***

### setBrightness

> **setBrightness**: (`brightness`) => `void`

Defined in: [ui/src/components/theme/ThemeProvider.tsx:61](https://github.com/Ramot-systems-inc/Bluz/blob/63296521214ae826e0ff098268bd95bd2448c9ff/ui/src/components/theme/ThemeProvider.tsx#L61)

Switches light/dark and keeps the current accent.

#### Parameters

##### brightness

[`Brightness`](Brightness.md)

#### Returns

`void`

***

### setTheme

> **setTheme**: (`theme`) => `void`

Defined in: [ui/src/components/theme/ThemeProvider.tsx:59](https://github.com/Ramot-systems-inc/Bluz/blob/63296521214ae826e0ff098268bd95bd2448c9ff/ui/src/components/theme/ThemeProvider.tsx#L59)

#### Parameters

##### theme

[`ThemeMode`](ThemeMode.md)

#### Returns

`void`

***

### theme

> **theme**: [`ThemeMode`](ThemeMode.md)

Defined in: [ui/src/components/theme/ThemeProvider.tsx:58](https://github.com/Ramot-systems-inc/Bluz/blob/63296521214ae826e0ff098268bd95bd2448c9ff/ui/src/components/theme/ThemeProvider.tsx#L58)
