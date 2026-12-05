[**TypeDoc API**](../../../../index.md)

***

[TypeDoc API](../../../../index.md) / [api-shared/types/student-view](../index.md) / REQUEST\_PATH\_HEADER

# Variable: REQUEST\_PATH\_HEADER

> `const` **REQUEST\_PATH\_HEADER**: `"x-bluz-request-path"` = `"x-bluz-request-path"`

Defined in: [ui/src/api-shared/types/student-view.ts:243](https://github.com/Ramot-systems-inc/Bluz/blob/a42e09613a592a44f64e725b03db997b5441cc54/ui/src/api-shared/types/student-view.ts#L243)

Set by `proxy.ts` only (always overwritten): the request path, so
`not-found.tsx`, which has no request object, can log unknown pages.
