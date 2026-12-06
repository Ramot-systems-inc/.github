[**TypeDoc API**](../../../../../index.md)

***

[TypeDoc API](../../../../../index.md) / [components/schedule/event-dialog/EventPrimaryDetails](../index.md) / NotesField

# Function: NotesField()

> **NotesField**(`__namedParameters`): `Element`

Defined in: [ui/src/components/schedule/event-dialog/EventPrimaryDetails.tsx:101](https://github.com/Ramot-systems-inc/Bluz/blob/dec51316c7096013cbb2c39bec3d45ad88ebd7ad/ui/src/components/schedule/event-dialog/EventPrimaryDetails.tsx#L101)

The notes field with its typewriter placeholder. Split out so the
animation's ~15 state updates a second re-render only this field, not the
name field and time pickers beside it (#653). Shared with the reservation
form, which passes its own `prompts`.

## Parameters

### \_\_namedParameters

#### notes

`string` \| `undefined`

#### onUpdate

(`u`) => `void`

#### prompts?

readonly `string`[] = `EVENT_PROMPTS`

## Returns

`Element`
