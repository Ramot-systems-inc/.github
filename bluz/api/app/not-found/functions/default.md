[**TypeDoc API**](../../../index.md)

***

[TypeDoc API](../../../index.md) / [app/not-found](../index.md) / default

# Function: default()

> **default**(): `Promise`\<`Element`\>

Defined in: [ui/src/app/not-found.tsx:13](https://github.com/Ramot-systems-inc/Bluz/blob/a42e09613a592a44f64e725b03db997b5441cc54/ui/src/app/not-found.tsx#L13)

Replaces Next's built-in 404, which renders English and LTR. Lives at the
app root so it also covers URLs that never reach the themed segments.

A student guessing at pages (`/teacher-view`) is logged here (#1085); the
page they see is identical either way.

## Returns

`Promise`\<`Element`\>
