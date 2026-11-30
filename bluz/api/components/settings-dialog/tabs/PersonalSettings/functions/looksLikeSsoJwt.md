[**TypeDoc API**](../../../../../index.md)

***

[TypeDoc API](../../../../../index.md) / [components/settings-dialog/tabs/PersonalSettings](../index.md) / looksLikeSsoJwt

# Function: looksLikeSsoJwt()

> **looksLikeSsoJwt**(`token`, `provider`): `boolean`

Defined in: [ui/src/components/settings-dialog/tabs/PersonalSettings.tsx:860](https://github.com/Ramot-systems-inc/Bluz/blob/03e15bdc9ef452c0710356f24d393463e6327b99/ui/src/components/settings-dialog/tabs/PersonalSettings.tsx#L860)

A pasted LiteLLM key that is really an SSO JWT (`eyJ…`). LiteLLM refuses it
with "LiteLLM Virtual Key expected … start with 'sk-'".

## Parameters

### token

`string`

### provider

`string` \| `undefined`

## Returns

`boolean`
