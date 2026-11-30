[**TypeDoc API**](../../../../../../index.md)

***

[TypeDoc API](../../../../../../index.md) / [app/api/ai/benchmark/route](../index.md) / GET

# Variable: GET

> `const` **GET**: (`request`, `context?`) => `Promise`\<`Response`\>

Defined in: [ui/src/app/api/ai/benchmark/route.ts:27](https://github.com/Ramot-systems-inc/Bluz/blob/03e15bdc9ef452c0710356f24d393463e6327b99/ui/src/app/api/ai/benchmark/route.ts#L27)

Assistant self-test against a fabricated fixture (#704).

Gated by the same staff session as `/api/ai/chat` and no more: any user can
point the deployment at a different model or key, so any user needs to be
able to check *theirs*. It is throttled hard instead, because a run costs
real tokens.

A run takes minutes — past a proxy's request timeout — so POST only starts
it in the background and answers at once; GET reports its state.

## Parameters

### request

`Request`

### context?

`any`

## Returns

`Promise`\<`Response`\>
