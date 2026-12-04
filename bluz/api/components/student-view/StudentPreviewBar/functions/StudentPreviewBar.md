[**TypeDoc API**](../../../../index.md)

***

[TypeDoc API](../../../../index.md) / [components/student-view/StudentPreviewBar](../index.md) / StudentPreviewBar

# Function: StudentPreviewBar()

> **StudentPreviewBar**(`__namedParameters`): `Element`

Defined in: [ui/src/components/student-view/StudentPreviewBar.tsx:50](https://github.com/Ramot-systems-inc/Bluz/blob/63296521214ae826e0ff098268bd95bd2448c9ff/ui/src/components/student-view/StudentPreviewBar.tsx#L50)

Staff-only banner over the student view: says plainly that this is a
preview, offers a way back, lets staff step to another day, and can push an
update that reloads every open student board (this preview included), and
sets how often the boards refresh on their own — they do not follow edits
live, so this interval is how staff changes reach students.

Rendered only when the *server* has confirmed Segel/Admin clearance — see
the page component. It is not a client-side gate.

## Parameters

### \_\_namedParameters

#### date?

`string`

#### defaultRefreshSeconds

`number`

The deployment default (`BLUZ_STUDENT_REFRESH_SECONDS`), shown until staff set one.

## Returns

`Element`
