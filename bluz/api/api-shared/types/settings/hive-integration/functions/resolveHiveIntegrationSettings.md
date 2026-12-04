[**TypeDoc API**](../../../../../index.md)

***

[TypeDoc API](../../../../../index.md) / [api-shared/types/settings/hive-integration](../index.md) / resolveHiveIntegrationSettings

# Function: resolveHiveIntegrationSettings()

> **resolveHiveIntegrationSettings**(`value`): [`HiveIntegrationSettings`](../type-aliases/HiveIntegrationSettings.md)

Defined in: [ui/src/api-shared/types/settings/hive-integration.ts:124](https://github.com/Ramot-systems-inc/Bluz/blob/63296521214ae826e0ff098268bd95bd2448c9ff/ui/src/api-shared/types/settings/hive-integration.ts#L124)

A stored setting made safe to act on: a missing or corrupt driver falls
back to the activator (behaviour before the setting), an unusable
calendar path is dropped so the sidecar keeps its own default, and an
unusable window falls back to ±24h.

## Parameters

### value

`Partial`\<[`HiveIntegrationSettings`](../type-aliases/HiveIntegrationSettings.md)\> \| `null` \| `undefined`

The stored value, or null when nothing was saved yet.

## Returns

[`HiveIntegrationSettings`](../type-aliases/HiveIntegrationSettings.md)

The settings to act on.
