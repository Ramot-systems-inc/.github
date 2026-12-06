[**TypeDoc API**](../../../../../index.md)

***

[TypeDoc API](../../../../../index.md) / [api-server/ai/tools/types](../index.md) / AiToolResult

# Type Alias: AiToolResult

> **AiToolResult** = `object`

Defined in: [ui/src/api-server/ai/tools/types.ts:51](https://github.com/Ramot-systems-inc/Bluz/blob/dec51316c7096013cbb2c39bec3d45ad88ebd7ad/ui/src/api-server/ai/tools/types.ts#L51)

## Properties

### data

> **data**: `unknown`

Defined in: [ui/src/api-server/ai/tools/types.ts:53](https://github.com/Ramot-systems-inc/Bluz/blob/dec51316c7096013cbb2c39bec3d45ad88ebd7ad/ui/src/api-server/ai/tools/types.ts#L53)

Returned to the model. Keep it compact — it is re-sent every turn.

***

### hints?

> `optional` **hints?**: `string`[]

Defined in: [ui/src/api-server/ai/tools/types.ts:61](https://github.com/Ramot-systems-inc/Bluz/blob/dec51316c7096013cbb2c39bec3d45ad88ebd7ad/ui/src/api-server/ai/tools/types.ts#L61)

Guidance that depends on what this call returned, e.g. a rule that only
matters when the payload holds people. Keeps the system prompt short:
the model learns a rule at the moment it needs it.

***

### summary

> **summary**: `string`

Defined in: [ui/src/api-server/ai/tools/types.ts:55](https://github.com/Ramot-systems-inc/Bluz/blob/dec51316c7096013cbb2c39bec3d45ad88ebd7ad/ui/src/api-server/ai/tools/types.ts#L55)

One Hebrew line shown in the chat transcript.
