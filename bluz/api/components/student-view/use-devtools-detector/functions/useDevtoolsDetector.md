[**TypeDoc API**](../../../../index.md)

***

[TypeDoc API](../../../../index.md) / [components/student-view/use-devtools-detector](../index.md) / useDevtoolsDetector

# Function: useDevtoolsDetector()

> **useDevtoolsDetector**(`enabled`): `void`

Defined in: [ui/src/components/student-view/use-devtools-detector.ts:50](https://github.com/Ramot-systems-inc/Bluz/blob/a42e09613a592a44f64e725b03db997b5441cc54/ui/src/components/student-view/use-devtools-detector.ts#L50)

Best-effort detection of browser DevTools on the student board (#1085).

Two heuristics: a docked panel (window-size gap), and an undocked one,
caught by a console-logged object whose `id` getter only runs when the
console is open and renders it. Neither is proof; both are reported to
the server, which logs the attempt against the session. Nothing changes
on screen.

## Parameters

### enabled

`boolean`

## Returns

`void`
