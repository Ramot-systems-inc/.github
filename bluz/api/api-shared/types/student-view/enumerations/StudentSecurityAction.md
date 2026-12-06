[**TypeDoc API**](../../../../index.md)

***

[TypeDoc API](../../../../index.md) / [api-shared/types/student-view](../index.md) / StudentSecurityAction

# Enumeration: StudentSecurityAction

Defined in: [ui/src/api-shared/types/student-view.ts:155](https://github.com/Ramot-systems-inc/Bluz/blob/dec51316c7096013cbb2c39bec3d45ad88ebd7ad/ui/src/api-shared/types/student-view.ts#L155)

Suspected malicious attempts recorded against a student's daily time record.
Each value names *what* was tried; the specifics ride in `detail`.

## Enumeration Members

### CLOCK\_TAMPERING

> **CLOCK\_TAMPERING**: `"clock-tampering"`

Defined in: [ui/src/api-shared/types/student-view.ts:179](https://github.com/Ramot-systems-inc/Bluz/blob/dec51316c7096013cbb2c39bec3d45ad88ebd7ad/ui/src/api-shared/types/student-view.ts#L179)

The board's device clock is more than [MAX\_STUDENT\_CLOCK\_SKEW\_MS](../variables/MAX_STUDENT_CLOCK_SKEW_MS.md)
off the server's (or the clock header is not a timestamp): a student
winding the clock to reach another day.

***

### DEVTOOLS\_OPENED

> **DEVTOOLS\_OPENED**: `"devtools-opened"`

Defined in: [ui/src/api-shared/types/student-view.ts:194](https://github.com/Ramot-systems-inc/Bluz/blob/dec51316c7096013cbb2c39bec3d45ad88ebd7ad/ui/src/api-shared/types/student-view.ts#L194)

Browser DevTools opened on the student board (best-effort, client-side).

***

### ENGAGEMENT\_TAMPERING

> **ENGAGEMENT\_TAMPERING**: `"engagement-tampering"`

Defined in: [ui/src/api-shared/types/student-view.ts:163](https://github.com/Ramot-systems-inc/Bluz/blob/dec51316c7096013cbb2c39bec3d45ad88ebd7ad/ui/src/api-shared/types/student-view.ts#L163)

A malformed engagement report — a body the board cannot produce.

***

### FORGED\_SESSION\_TOKEN

> **FORGED\_SESSION\_TOKEN**: `"forged-session-token"`

Defined in: [ui/src/api-shared/types/student-view.ts:165](https://github.com/Ramot-systems-inc/Bluz/blob/dec51316c7096013cbb2c39bec3d45ad88ebd7ad/ui/src/api-shared/types/student-view.ts#L165)

A session cookie that fails decryption: forged or altered, not merely expired.

***

### FUTURE\_DATE\_PROBE

> **FUTURE\_DATE\_PROBE**: `"future-date-probe"`

Defined in: [ui/src/api-shared/types/student-view.ts:185](https://github.com/Ramot-systems-inc/Bluz/blob/dec51316c7096013cbb2c39bec3d45ad88ebd7ad/ui/src/api-shared/types/student-view.ts#L185)

A page or API request whose `?date=` lies more than
[FUTURE\_DATE\_PROBE\_MS](../variables/FUTURE_DATE_PROBE_MS.md) ahead: reaching for a schedule that is
not out yet. Seen in `proxy.ts`, so pages count, not only APIs.

***

### HEADER\_TAMPERING

> **HEADER\_TAMPERING**: `"header-tampering"`

Defined in: [ui/src/api-shared/types/student-view.ts:173](https://github.com/Ramot-systems-inc/Bluz/blob/dec51316c7096013cbb2c39bec3d45ad88ebd7ad/ui/src/api-shared/types/student-view.ts#L173)

Headers a browser never sends — Next.js internals, verb/path overrides,
spoofed client addresses. nginx strips them and names them in
[HEADER\_TAMPERING\_HEADER](../variables/HEADER_TAMPERING_HEADER.md).

***

### INVALID\_ACCESS\_TOKEN

> **INVALID\_ACCESS\_TOKEN**: `"invalid-access-token"`

Defined in: [ui/src/api-shared/types/student-view.ts:167](https://github.com/Ramot-systems-inc/Bluz/blob/dec51316c7096013cbb2c39bec3d45ad88ebd7ad/ui/src/api-shared/types/student-view.ts#L167)

A bearer token that is not a live Bluz access token.

***

### NON\_BROWSER\_CLIENT

> **NON\_BROWSER\_CLIENT**: `"non-browser-client"`

Defined in: [ui/src/api-shared/types/student-view.ts:199](https://github.com/Ramot-systems-inc/Bluz/blob/dec51316c7096013cbb2c39bec3d45ad88ebd7ad/ui/src/api-shared/types/student-view.ts#L199)

A request whose User-Agent is empty or not a normal browser (`curl`,
`python-requests`, `httpx`, …). Spoofable, so a signal, not proof.

***

### PARAM\_TAMPERING

> **PARAM\_TAMPERING**: `"param-tampering"`

Defined in: [ui/src/api-shared/types/student-view.ts:161](https://github.com/Ramot-systems-inc/Bluz/blob/dec51316c7096013cbb2c39bec3d45ad88ebd7ad/ui/src/api-shared/types/student-view.ts#L161)

A Hanich session sent query parameters the board never sends (`?date=`, `?it=`, …).

***

### STAFF\_API\_PROBE

> **STAFF\_API\_PROBE**: `"staff-api-probe"`

Defined in: [ui/src/api-shared/types/student-view.ts:157](https://github.com/Ramot-systems-inc/Bluz/blob/dec51316c7096013cbb2c39bec3d45ad88ebd7ad/ui/src/api-shared/types/student-view.ts#L157)

A Hanich session called a staff-only API.

***

### UNAUTHORIZED\_PROBE

> **UNAUTHORIZED\_PROBE**: `"unauthorized-probe"`

Defined in: [ui/src/api-shared/types/student-view.ts:192](https://github.com/Ramot-systems-inc/Bluz/blob/dec51316c7096013cbb2c39bec3d45ad88ebd7ad/ui/src/api-shared/types/student-view.ts#L192)

A protected API called with no session at all, or a tier refused at the proxy.

***

### UNKNOWN\_PAGE

> **UNKNOWN\_PAGE**: `"unknown-page"`

Defined in: [ui/src/api-shared/types/student-view.ts:190](https://github.com/Ramot-systems-inc/Bluz/blob/dec51316c7096013cbb2c39bec3d45ad88ebd7ad/ui/src/api-shared/types/student-view.ts#L190)

A non-API page that does not exist (`/teacher-view`): guessing at staff
pages. Logged from the root `[...unknown]` page; the student still sees the plain 404.

***

### UNKNOWN\_ROUTE

> **UNKNOWN\_ROUTE**: `"unknown-route"`

Defined in: [ui/src/api-shared/types/student-view.ts:159](https://github.com/Ramot-systems-inc/Bluz/blob/dec51316c7096013cbb2c39bec3d45ad88ebd7ad/ui/src/api-shared/types/student-view.ts#L159)

A Hanich session requested an API path that does not exist (dir-busting).
