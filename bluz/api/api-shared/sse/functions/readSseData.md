[**TypeDoc API**](../../../index.md)

***

[TypeDoc API](../../../index.md) / [api-shared/sse](../index.md) / readSseData

# Function: readSseData()

> **readSseData**(`body`): `AsyncGenerator`\<`string`\>

Defined in: [ui/src/api-shared/sse.ts:31](https://github.com/Ramot-systems-inc/Bluz/blob/dec51316c7096013cbb2c39bec3d45ad88ebd7ad/ui/src/api-shared/sse.ts#L31)

Yields the payload of each `data:` line in an SSE body.

The tail of a chunk is buffered until a newline completes it. Comment lines
(`:` prefix, used by some backends as a keep-alive while a request queues)
are skipped, and the stream ends at [SSE\_DONE\_SENTINEL](../variables/SSE_DONE_SENTINEL.md).

## Parameters

### body

`ReadableStream`\<`Uint8Array`\<`ArrayBufferLike`\>\>

A response body stream.

## Returns

`AsyncGenerator`\<`string`\>

## Example

```ts
for await (const payload of readSseData(response.body)) {
    handle(JSON.parse(payload));
}
```
