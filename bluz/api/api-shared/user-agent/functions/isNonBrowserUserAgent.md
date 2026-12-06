[**TypeDoc API**](../../../index.md)

***

[TypeDoc API](../../../index.md) / [api-shared/user-agent](../index.md) / isNonBrowserUserAgent

# Function: isNonBrowserUserAgent()

> **isNonBrowserUserAgent**(`userAgent`): `boolean`

Defined in: [ui/src/api-shared/user-agent.ts:42](https://github.com/Ramot-systems-inc/Bluz/blob/dec51316c7096013cbb2c39bec3d45ad88ebd7ad/ui/src/api-shared/user-agent.ts#L42)

True when `userAgent` is missing, empty, a known non-browser client, or
simply does not look like a Mozilla-based browser (Chrome, Firefox, Edge,
Safari incl. iOS all send `Mozilla/5.0 …`).

## Parameters

### userAgent

`string` \| `null` \| `undefined`

## Returns

`boolean`
