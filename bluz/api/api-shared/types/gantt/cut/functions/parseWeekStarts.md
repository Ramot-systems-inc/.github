[**TypeDoc API**](../../../../../index.md)

***

[TypeDoc API](../../../../../index.md) / [api-shared/types/gantt/cut](../index.md) / parseWeekStarts

# Function: parseWeekStarts()

> **parseWeekStarts**(`raw`): `string`[] \| `undefined`

Defined in: [ui/src/api-shared/types/gantt/cut.ts:94](https://github.com/Ramot-systems-inc/Bluz/blob/dec51316c7096013cbb2c39bec3d45ad88ebd7ad/ui/src/api-shared/types/gantt/cut.ts#L94)

A reload's `weekStarts` (#1070). Omitted ⇒ undefined. An empty list is
rejected rather than read as "no limit", so a range that resolved to no
weeks can never reload the whole gantt.

## Parameters

### raw

`unknown`

## Returns

`string`[] \| `undefined`
