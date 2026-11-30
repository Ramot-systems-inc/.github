[**TypeDoc API**](../../../../../../../index.md)

***

[TypeDoc API](../../../../../../../index.md) / [components/settings-dialog/tabs/global/iteration-settings/values](../index.md) / toDateInputValue

# Function: toDateInputValue()

> **toDateInputValue**(`value`): `string`

Defined in: [ui/src/components/settings-dialog/tabs/global/iteration-settings/values.ts:14](https://github.com/Ramot-systems-inc/Bluz/blob/03e15bdc9ef452c0710356f24d393463e6327b99/ui/src/components/settings-dialog/tabs/global/iteration-settings/values.ts#L14)

Date/string → yyyy-mm-dd for a native date input; "" when unset/invalid.

Formatted in the venue timezone, not UTC. A date-only picker stores local
midnight, and Asia/Jerusalem is UTC+2/+3, so slicing `toISOString()` reported
every iteration as starting the previous day.

## Parameters

### value

`string` \| `Date` \| `null` \| `undefined`

## Returns

`string`
