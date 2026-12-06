[**TypeDoc API**](../../../../index.md)

***

[TypeDoc API](../../../../index.md) / [api-shared/types/student-view](../index.md) / ApiStudentEngagementPostPayload

# Type Alias: ApiStudentEngagementPostPayload

> **ApiStudentEngagementPostPayload** = `object`

Defined in: [ui/src/api-shared/types/student-view.ts:138](https://github.com/Ramot-systems-inc/Bluz/blob/dec51316c7096013cbb2c39bec3d45ad88ebd7ad/ui/src/api-shared/types/student-view.ts#L138)

Focused-time report (#656). The day and the identity are both decided
server-side — the client says only *how long*, never who or when.

## Properties

### devtools?

> `optional` **devtools?**: `string`

Defined in: [ui/src/api-shared/types/student-view.ts:144](https://github.com/Ramot-systems-inc/Bluz/blob/dec51316c7096013cbb2c39bec3d45ad88ebd7ad/ui/src/api-shared/types/student-view.ts#L144)

Set only when the board detected browser DevTools (#1085): which
heuristic fired (`size`, `console`). Logged as a security attempt.

***

### seconds

> **seconds**: `number`

Defined in: [ui/src/api-shared/types/student-view.ts:139](https://github.com/Ramot-systems-inc/Bluz/blob/dec51316c7096013cbb2c39bec3d45ad88ebd7ad/ui/src/api-shared/types/student-view.ts#L139)
