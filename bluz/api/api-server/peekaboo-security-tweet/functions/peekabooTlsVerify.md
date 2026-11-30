[**TypeDoc API**](../../../index.md)

***

[TypeDoc API](../../../index.md) / [api-server/peekaboo-security-tweet](../index.md) / peekabooTlsVerify

# Function: peekabooTlsVerify()

> **peekabooTlsVerify**(`value?`): `boolean`

Defined in: [ui/src/api-server/peekaboo-security-tweet.ts:26](https://github.com/Ramot-systems-inc/Bluz/blob/03e15bdc9ef452c0710356f24d393463e6327b99/ui/src/api-server/peekaboo-security-tweet.ts#L26)

Peek-a-Boo usually sits behind an internal, self-signed certificate, and an
alert that dies on a TLS handshake is worse than none: certificate checks
are off for this one destination only, whatever NODE_TLS_REJECT_UNAUTHORIZED
says for the rest of the process. `PEEKABOO_TLS_VERIFY=true` turns them back
on for deployments where Peek-a-Boo has a trusted certificate.

## Parameters

### value?

`string` \| `undefined`

## Returns

`boolean`
