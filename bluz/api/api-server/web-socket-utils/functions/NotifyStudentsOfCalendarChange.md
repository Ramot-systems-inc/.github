[**TypeDoc API**](../../../index.md)

***

[TypeDoc API](../../../index.md) / [api-server/web-socket-utils](../index.md) / NotifyStudentsOfCalendarChange

# Function: NotifyStudentsOfCalendarChange()

> **NotifyStudentsOfCalendarChange**(`iterationId?`): `void`

Defined in: [ui/src/api-server/web-socket-utils.ts:214](https://github.com/Ramot-systems-inc/Bluz/blob/63296521214ae826e0ff098268bd95bd2448c9ff/ui/src/api-server/web-socket-utils.ts#L214)

Tells student boards that the current iteration's calendar changed, so they
refetch (#656).

Deliberately payload-free. Students may not receive event data over the
wire at all; the refetch goes through `/api/student-view/schedule`, which is
where the whole student projection — the field allow-list, the hidden-event
exclusion, the single-day window — is applied. Sending the changed event
here instead would put every one of those guarantees on the wrong side of
the boundary.

Only current-iteration writes ping: a student's board is pinned to the
current iteration server-side and has no concept of any other. The staff UI
always sends the current iteration's real id (`?it=` is backfilled), so an
explicit id is checked against the registry rather than read as "past" —
otherwise no staff edit ever reached a student board.

## Parameters

### iterationId?

`string`

The iteration that was written to, if any.

## Returns

`void`
