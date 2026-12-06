[**TypeDoc API**](../../../index.md)

***

[TypeDoc API](../../../index.md) / [app/not-found](../index.md) / default

# Function: default()

> **default**(): `Element`

Defined in: [ui/src/app/not-found.tsx:12](https://github.com/Ramot-systems-inc/Bluz/blob/dec51316c7096013cbb2c39bec3d45ad88ebd7ad/ui/src/app/not-found.tsx#L12)

Replaces Next's built-in 404, which renders English and LTR. Lives at the
app root so it also covers URLs that never reach the themed segments.

Logs nothing: Next renders it inside every page's tree as the 404
boundary's fallback. Unknown pages are logged by `[...unknown]/page.tsx`.

## Returns

`Element`
