[**TypeDoc API**](../../../index.md)

***

[TypeDoc API](../../../index.md) / [api-server/db-student-engagement](../index.md) / listStudentEngagementForDate

# Function: listStudentEngagementForDate()

> **listStudentEngagementForDate**(`date`): `Promise`\<[`StudentEngagementDocument`](../../mongo-db-controller/type-aliases/StudentEngagementDocument.md)[]\>

Defined in: [ui/src/api-server/db-student-engagement.ts:87](https://github.com/Ramot-systems-inc/Bluz/blob/dec51316c7096013cbb2c39bec3d45ad88ebd7ad/ui/src/api-server/db-student-engagement.ts#L87)

Every record for one day — focused time and security attempts together.
Staff-only callers (the student monitor).

## Parameters

### date

`string`

## Returns

`Promise`\<[`StudentEngagementDocument`](../../mongo-db-controller/type-aliases/StudentEngagementDocument.md)[]\>
