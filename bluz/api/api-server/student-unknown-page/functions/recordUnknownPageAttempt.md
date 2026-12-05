[**TypeDoc API**](../../../index.md)

***

[TypeDoc API](../../../index.md) / [api-server/student-unknown-page](../index.md) / recordUnknownPageAttempt

# Function: recordUnknownPageAttempt()

> **recordUnknownPageAttempt**(): `Promise`\<`void`\>

Defined in: [ui/src/api-server/student-unknown-page.ts:18](https://github.com/Ramot-systems-inc/Bluz/blob/a42e09613a592a44f64e725b03db997b5441cc54/ui/src/api-server/student-unknown-page.ts#L18)

Logs a Hanich request for a non-API page that does not exist (#1085).
Called from `not-found.tsx`; `/api/*` misses are logged by the API
catch-all, so they are skipped here and never counted twice.

Never throws: the student must see the same 404 either way.

## Returns

`Promise`\<`void`\>
