[**TypeDoc API**](../../../../../index.md)

***

[TypeDoc API](../../../../../index.md) / [components/schedule/event-dialog/ReserverField](../index.md) / reserverToSelectValue

# Function: reserverToSelectValue()

> **reserverToSelectValue**(`reserver`): `string` \| `number`

Defined in: [ui/src/components/schedule/event-dialog/ReserverField.tsx:35](https://github.com/Ramot-systems-inc/Bluz/blob/dec51316c7096013cbb2c39bec3d45ad88ebd7ad/ui/src/components/schedule/event-dialog/ReserverField.tsx#L35)

The picker's value for a reserver: a staff member is their Hive id (a
number), the way the event dialog's people pickers hold them; an outsider is
their `outsider-…` id. Anything else is a free-text id written before the
picker existed (or by the CLI), kept as its own string.

## Parameters

### reserver

`Pick`\<[`ReserverDetails`](../type-aliases/ReserverDetails.md), `"reserverId"` \| `"reserverType"`\>

## Returns

`string` \| `number`
