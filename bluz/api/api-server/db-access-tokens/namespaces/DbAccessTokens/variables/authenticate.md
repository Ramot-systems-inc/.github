[**TypeDoc API**](../../../../../index.md)

***

[TypeDoc API](../../../../../index.md) / [api-server/db-access-tokens](../../../index.md) / [DbAccessTokens](../index.md) / authenticate

# Variable: authenticate

> `const` **authenticate**: (`token`) => `Promise`\<[`AccessTokenDocument`](../../../type-aliases/AccessTokenDocument.md) \| `null`\> = `authenticateToken`

Defined in: [ui/src/api-server/db-access-tokens.ts:179](https://github.com/Ramot-systems-inc/Bluz/blob/dec51316c7096013cbb2c39bec3d45ad88ebd7ad/ui/src/api-server/db-access-tokens.ts#L179)

Resolve a presented token to its document, or null when it is malformed,
unknown, revoked or expired. Expiry is checked here rather than left to the
TTL index, which only sweeps on a ~60s cadence and keeps expired tokens
around for the UI on purpose.

## Parameters

### token

`string`

## Returns

`Promise`\<[`AccessTokenDocument`](../../../type-aliases/AccessTokenDocument.md) \| `null`\>
