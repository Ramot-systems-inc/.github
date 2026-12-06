[**TypeDoc API**](../../../index.md)

***

[TypeDoc API](../../../index.md) / [api-server/student-unknown-page](../index.md) / recordUnknownPageAttempt

# Function: recordUnknownPageAttempt()

> **recordUnknownPageAttempt**(`path`): `Promise`\<`void`\>

Defined in: [ui/src/api-server/student-unknown-page.ts:13](https://github.com/Ramot-systems-inc/Bluz/blob/dec51316c7096013cbb2c39bec3d45ad88ebd7ad/ui/src/api-server/student-unknown-page.ts#L13)

Logs a Hanich request for a non-API page that does not exist (#1085).
Called from the root `[...unknown]` page, which only real misses reach;
`/api/*` misses are logged by the API catch-all.

Never throws: the student must see the same 404 either way.

## Parameters

### path

`string`

## Returns

`Promise`\<`void`\>
