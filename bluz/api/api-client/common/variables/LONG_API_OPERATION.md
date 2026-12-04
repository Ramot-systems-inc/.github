[**TypeDoc API**](../../../index.md)

***

[TypeDoc API](../../../index.md) / [api-client/common](../index.md) / LONG\_API\_OPERATION

# Variable: LONG\_API\_OPERATION

> `const` **LONG\_API\_OPERATION**: `object`

Defined in: [ui/src/api-client/common.ts:22](https://github.com/Ramot-systems-inc/Bluz/blob/63296521214ae826e0ff098268bd95bd2448c9ff/ui/src/api-client/common.ts#L22)

Ceiling for bulk server-side operations (cut, reload, restore, sync). They
routinely outlive the default, and aborting the fetch does not stop the
server: the user saw "aborted", retried, and ran the write twice.

## Type Declaration

### timeoutMs

> `readonly` **timeoutMs**: `number`
