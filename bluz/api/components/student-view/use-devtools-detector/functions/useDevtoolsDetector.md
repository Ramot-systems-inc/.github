[**TypeDoc API**](../../../../index.md)

***

[TypeDoc API](../../../../index.md) / [components/student-view/use-devtools-detector](../index.md) / useDevtoolsDetector

# Function: useDevtoolsDetector()

> **useDevtoolsDetector**(`enabled`): `void`

Defined in: [ui/src/components/student-view/use-devtools-detector.ts:34](https://github.com/Ramot-systems-inc/Bluz/blob/dec51316c7096013cbb2c39bec3d45ad88ebd7ad/ui/src/components/student-view/use-devtools-detector.ts#L34)

Best-effort detection of browser DevTools on the student board (#1085).

A console-logged object whose `id` getter only runs when the console is
open and renders it. Not proof; reported to the server, which logs the
attempt against the session. Nothing changes on screen.

No window-size heuristic: the outer/inner gap also comes from zoom,
sidebars and OS chrome, and raised too many false positives.

## Parameters

### enabled

`boolean`

## Returns

`void`
