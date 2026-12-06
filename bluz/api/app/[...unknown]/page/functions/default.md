[**TypeDoc API**](../../../../index.md)

***

[TypeDoc API](../../../../index.md) / [app/\[...unknown\]/page](../index.md) / default

# Function: default()

> **default**(`__namedParameters`): `Promise`\<`never`\>

Defined in: [ui/src/app/\[...unknown\]/page.tsx:16](https://github.com/Ramot-systems-inc/Bluz/blob/dec51316c7096013cbb2c39bec3d45ad88ebd7ad/ui/src/app/[...unknown]/page.tsx#L16)

Every page path no real page matches lands here — Next resolves a
catch-all last, the page twin of `api/[...unknown]`. Logs a student's miss
(#1085), then renders the root `not-found.tsx` like any other 404.

Not logged from `not-found.tsx` itself: Next renders that as the 404
boundary's fallback inside every page's tree, so it ran on `/` and
`/student-view` too.

## Parameters

### \_\_namedParameters

`Props`

## Returns

`Promise`\<`never`\>
