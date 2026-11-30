[**TypeDoc API**](../../../../../../index.md)

***

[TypeDoc API](../../../../../../index.md) / [components/schedule/calendar/calendar/use-snapshot-restore](../index.md) / useSnapshotRestore

# Function: useSnapshotRestore()

> **useSnapshotRestore**(): (`snapshotId`, `eventIds?`) => `Promise`\<`boolean`\>

Defined in: [ui/src/components/schedule/calendar/calendar/use-snapshot-restore.ts:16](https://github.com/Ramot-systems-inc/Bluz/blob/03e15bdc9ef452c0710356f24d393463e6327b99/ui/src/components/schedule/calendar/calendar/use-snapshot-restore.ts#L16)

Runs a server-side snapshot restore — all of it, or just `eventIds` — and
returns to the live schedule to show the result. The calendar is refetched
rather than set locally: a local set would become an undo step, and undoing
it would push the pre-restore schedule back to the server.

## Returns

Restores; resolves to whether it succeeded (failures are reported).

(`snapshotId`, `eventIds?`) => `Promise`\<`boolean`\>
