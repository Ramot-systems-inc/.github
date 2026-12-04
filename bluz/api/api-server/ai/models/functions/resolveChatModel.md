[**TypeDoc API**](../../../../index.md)

***

[TypeDoc API](../../../../index.md) / [api-server/ai/models](../index.md) / resolveChatModel

# Function: resolveChatModel()

> **resolveChatModel**(`provider`, `requested`, `hasOwnKey`): `Promise`\<`string` \| `undefined`\>

Defined in: [ui/src/api-server/ai/models.ts:64](https://github.com/Ramot-systems-inc/Bluz/blob/63296521214ae826e0ff098268bd95bd2448c9ff/ui/src/api-server/ai/models.ts#L64)

The model to send for this user's chat, or undefined for the server default.

## Parameters

### provider

[`AiProvider`](../../provider/type-aliases/AiProvider.md)

The provider the chat will use.

### requested

`string` \| `undefined`

The user's personal model setting ("" = default).

### hasOwnKey

`boolean`

The user chats on their own API key.

## Returns

`Promise`\<`string` \| `undefined`\>
