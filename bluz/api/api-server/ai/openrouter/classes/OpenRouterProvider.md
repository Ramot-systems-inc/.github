[**TypeDoc API**](../../../../index.md)

***

[TypeDoc API](../../../../index.md) / [api-server/ai/openrouter](../index.md) / OpenRouterProvider

# Class: OpenRouterProvider

Defined in: [ui/src/api-server/ai/openrouter.ts:16](https://github.com/Ramot-systems-inc/Bluz/blob/63296521214ae826e0ff098268bd95bd2448c9ff/ui/src/api-server/ai/openrouter.ts#L16)

## Extends

- [`OpenAiCompatibleProvider`](../../openai-compatible/classes/OpenAiCompatibleProvider.md)

## Constructors

### Constructor

> **new OpenRouterProvider**(`options`): `OpenRouterProvider`

Defined in: [ui/src/api-server/ai/openrouter.ts:18](https://github.com/Ramot-systems-inc/Bluz/blob/63296521214ae826e0ff098268bd95bd2448c9ff/ui/src/api-server/ai/openrouter.ts#L18)

#### Parameters

##### options

###### apiKey

`string`

###### baseUrl?

`string`

###### defaultModel?

`string`

###### referer?

`string`

Attribution headers; OpenRouter uses them for rate-limit tiers.

###### title?

`string`

#### Returns

`OpenRouterProvider`

#### Overrides

[`OpenAiCompatibleProvider`](../../openai-compatible/classes/OpenAiCompatibleProvider.md).[`constructor`](../../openai-compatible/classes/OpenAiCompatibleProvider.md#constructor)

## Properties

### defaultModel

> `readonly` **defaultModel**: `string`

Defined in: [ui/src/api-server/ai/openai-compatible.ts:175](https://github.com/Ramot-systems-inc/Bluz/blob/63296521214ae826e0ff098268bd95bd2448c9ff/ui/src/api-server/ai/openai-compatible.ts#L175)

Model used when a request does not name one.

#### Inherited from

[`OpenAiCompatibleProvider`](../../openai-compatible/classes/OpenAiCompatibleProvider.md).[`defaultModel`](../../openai-compatible/classes/OpenAiCompatibleProvider.md#defaultmodel)

***

### name

> `readonly` **name**: `string`

Defined in: [ui/src/api-server/ai/openai-compatible.ts:174](https://github.com/Ramot-systems-inc/Bluz/blob/63296521214ae826e0ff098268bd95bd2448c9ff/ui/src/api-server/ai/openai-compatible.ts#L174)

Stable identifier, used in logs and in `AI_PROVIDER`.

#### Inherited from

[`OpenAiCompatibleProvider`](../../openai-compatible/classes/OpenAiCompatibleProvider.md).[`name`](../../openai-compatible/classes/OpenAiCompatibleProvider.md#name)

## Methods

### chat()

> **chat**(`request`): `Promise`\<[`AiChatResult`](../../../../api-shared/types/ai/type-aliases/AiChatResult.md)\>

Defined in: [ui/src/api-server/ai/openai-compatible.ts:208](https://github.com/Ramot-systems-inc/Bluz/blob/63296521214ae826e0ff098268bd95bd2448c9ff/ui/src/api-server/ai/openai-compatible.ts#L208)

One-shot completion, for callers with nothing to stream to.

#### Parameters

##### request

[`AiChatRequest`](../../provider/type-aliases/AiChatRequest.md)

#### Returns

`Promise`\<[`AiChatResult`](../../../../api-shared/types/ai/type-aliases/AiChatResult.md)\>

#### Inherited from

[`OpenAiCompatibleProvider`](../../openai-compatible/classes/OpenAiCompatibleProvider.md).[`chat`](../../openai-compatible/classes/OpenAiCompatibleProvider.md#chat)

***

### listModels()

> **listModels**(`signal?`): `Promise`\<[`AiModelInfo`](../../../../api-shared/types/ai-models/type-aliases/AiModelInfo.md)[]\>

Defined in: [ui/src/api-server/ai/openai-compatible.ts:308](https://github.com/Ramot-systems-inc/Bluz/blob/63296521214ae826e0ff098268bd95bd2448c9ff/ui/src/api-server/ai/openai-compatible.ts#L308)

`GET {baseUrl}/models`. With Open WebUI the base URL is `…/api`, so this
is its `/api/models`; OpenAI, OpenRouter and vLLM answer the same path.

#### Parameters

##### signal?

`AbortSignal`

#### Returns

`Promise`\<[`AiModelInfo`](../../../../api-shared/types/ai-models/type-aliases/AiModelInfo.md)[]\>

#### Inherited from

[`OpenAiCompatibleProvider`](../../openai-compatible/classes/OpenAiCompatibleProvider.md).[`listModels`](../../openai-compatible/classes/OpenAiCompatibleProvider.md#listmodels)

***

### streamChat()

> **streamChat**(`request`): `AsyncIterable`\<[`AiProviderEvent`](../../provider/type-aliases/AiProviderEvent.md)\>

Defined in: [ui/src/api-server/ai/openai-compatible.ts:233](https://github.com/Ramot-systems-inc/Bluz/blob/63296521214ae826e0ff098268bd95bd2448c9ff/ui/src/api-server/ai/openai-compatible.ts#L233)

Incremental completion. Yields text as it arrives and terminates with a
single `final` frame carrying tool calls and usage.

#### Parameters

##### request

[`AiChatRequest`](../../provider/type-aliases/AiChatRequest.md)

#### Returns

`AsyncIterable`\<[`AiProviderEvent`](../../provider/type-aliases/AiProviderEvent.md)\>

#### Inherited from

[`OpenAiCompatibleProvider`](../../openai-compatible/classes/OpenAiCompatibleProvider.md).[`streamChat`](../../openai-compatible/classes/OpenAiCompatibleProvider.md#streamchat)
