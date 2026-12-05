[**TypeDoc API**](../../../../index.md)

***

[TypeDoc API](../../../../index.md) / [api-shared/types/ai-models](../index.md) / ApiAiModelsResponse

# Type Alias: ApiAiModelsResponse

> **ApiAiModelsResponse** = `object`

Defined in: [ui/src/api-shared/types/ai-models.ts:16](https://github.com/Ramot-systems-inc/Bluz/blob/a42e09613a592a44f64e725b03db997b5441cc54/ui/src/api-shared/types/ai-models.ts#L16)

## Properties

### defaultModel

> **defaultModel**: `string`

Defined in: [ui/src/api-shared/types/ai-models.ts:20](https://github.com/Ramot-systems-inc/Bluz/blob/a42e09613a592a44f64e725b03db997b5441cc54/ui/src/api-shared/types/ai-models.ts#L20)

The server's configured `AI_MODEL`.

***

### error?

> `optional` **error?**: `string`

Defined in: [ui/src/api-shared/types/ai-models.ts:24](https://github.com/Ramot-systems-inc/Bluz/blob/a42e09613a592a44f64e725b03db997b5441cc54/ui/src/api-shared/types/ai-models.ts#L24)

Why the list is empty, when listing failed.

***

### models

> **models**: [`AiModelInfo`](AiModelInfo.md)[]

Defined in: [ui/src/api-shared/types/ai-models.ts:18](https://github.com/Ramot-systems-inc/Bluz/blob/a42e09613a592a44f64e725b03db997b5441cc54/ui/src/api-shared/types/ai-models.ts#L18)

Empty when the backend cannot list models; the UI falls back to free text.

***

### provider?

> `optional` **provider?**: `string`

Defined in: [ui/src/api-shared/types/ai-models.ts:22](https://github.com/Ramot-systems-inc/Bluz/blob/a42e09613a592a44f64e725b03db997b5441cc54/ui/src/api-shared/types/ai-models.ts#L22)

The backend in use (`AI_PROVIDER`), so Settings can check a pasted key's shape.
