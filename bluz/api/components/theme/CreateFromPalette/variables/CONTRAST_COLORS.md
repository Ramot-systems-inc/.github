[**TypeDoc API**](../../../../index.md)

***

[TypeDoc API](../../../../index.md) / [components/theme/CreateFromPalette](../index.md) / CONTRAST\_COLORS

# Variable: CONTRAST\_COLORS

> `const` **CONTRAST\_COLORS**: `object`

Defined in: [ui/src/components/theme/CreateFromPalette.ts:46](https://github.com/Ramot-systems-inc/Bluz/blob/a42e09613a592a44f64e725b03db997b5441cc54/ui/src/components/theme/CreateFromPalette.ts#L46)

Text colors, checked by `tests/backend/theme-contrast.test.ts`.

- Light mode keeps the brand turquoise `#67C8DD` and orange `#ED6C02` as
  text and icon colors; darkening them made the app look worse (#938).
- Red `#F44336` is 4.39:1 on the dark paper, so dark mode lightens it (#826).

## Type Declaration

### darkError

> `readonly` **darkError**: `"#FF6B5E"` = `"#FF6B5E"`

### darkPrimaryText

> `readonly` **darkPrimaryText**: `"#67C8DD"` = `"#67C8DD"`

### lightPrimaryText

> `readonly` **lightPrimaryText**: `"#67C8DD"` = `"#67C8DD"`

### lightWarning

> `readonly` **lightWarning**: `"#ED6C02"` = `"#ED6C02"`
