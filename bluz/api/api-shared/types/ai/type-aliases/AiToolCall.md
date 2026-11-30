[**TypeDoc API**](../../../../index.md)

***

[TypeDoc API](../../../../index.md) / [api-shared/types/ai](../index.md) / AiToolCall

# Type Alias: AiToolCall

> **AiToolCall** = `object`

Defined in: [ui/src/api-shared/types/ai.ts:28](https://github.com/Ramot-systems-inc/Bluz/blob/03e15bdc9ef452c0710356f24d393463e6327b99/ui/src/api-shared/types/ai.ts#L28)

A tool invocation requested by the model. `arguments` stays a raw JSON
string, exactly as the model emitted it: it is not always valid JSON, and
the transcript replayed on the next turn must be byte-identical to what the
backend produced.

## Properties

### arguments

> **arguments**: `string`

Defined in: [ui/src/api-shared/types/ai.ts:31](https://github.com/Ramot-systems-inc/Bluz/blob/03e15bdc9ef452c0710356f24d393463e6327b99/ui/src/api-shared/types/ai.ts#L31)

***

### id

> **id**: `string`

Defined in: [ui/src/api-shared/types/ai.ts:29](https://github.com/Ramot-systems-inc/Bluz/blob/03e15bdc9ef452c0710356f24d393463e6327b99/ui/src/api-shared/types/ai.ts#L29)

***

### name

> **name**: `string`

Defined in: [ui/src/api-shared/types/ai.ts:30](https://github.com/Ramot-systems-inc/Bluz/blob/03e15bdc9ef452c0710356f24d393463e6327b99/ui/src/api-shared/types/ai.ts#L30)
