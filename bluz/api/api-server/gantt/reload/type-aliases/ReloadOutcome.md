[**TypeDoc API**](../../../../index.md)

***

[TypeDoc API](../../../../index.md) / [api-server/gantt/reload](../index.md) / ReloadOutcome

# Type Alias: ReloadOutcome

> **ReloadOutcome** = \{ `error`: [`ApiCurriculumReloadError`](../../../../api-shared/types/gantt/reload/type-aliases/ApiCurriculumReloadError.md); `ok`: `false`; \} \| \{ `ok`: `true`; `result`: [`ApiCurriculumReloadResponse`](../../../../api-shared/types/gantt/reload/type-aliases/ApiCurriculumReloadResponse.md); \}

Defined in: [ui/src/api-server/gantt/reload.ts:56](https://github.com/Ramot-systems-inc/Bluz/blob/a42e09613a592a44f64e725b03db997b5441cc54/ui/src/api-server/gantt/reload.ts#L56)

Schedule reload ("עדכון הלו״ז לפי הגאנט"): re-plans a curriculum that was
already cut and reconciles the difference into the linked iteration's
schedule — adding new occurrences, retiming changed ones and archiving ones
the gantt dropped.

Precedence: an event a human edited after the cut wins. Such events are
reported as conflicts and skipped unless the caller passes their ids in
`overrideEventIds`. "Edited by a human" comes from the event change log
(`db-event-history`), never from guessing at field values.
