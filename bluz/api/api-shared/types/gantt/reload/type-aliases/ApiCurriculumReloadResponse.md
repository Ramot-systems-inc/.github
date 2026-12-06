[**TypeDoc API**](../../../../../index.md)

***

[TypeDoc API](../../../../../index.md) / [api-shared/types/gantt/reload](../index.md) / ApiCurriculumReloadResponse

# Type Alias: ApiCurriculumReloadResponse

> **ApiCurriculumReloadResponse** = `object`

Defined in: [ui/src/api-shared/types/gantt/reload.ts:113](https://github.com/Ramot-systems-inc/Bluz/blob/dec51316c7096013cbb2c39bec3d45ad88ebd7ad/ui/src/api-shared/types/gantt/reload.ts#L113)

## Properties

### addedEvents

> **addedEvents**: `number`

Defined in: [ui/src/api-shared/types/gantt/reload.ts:118](https://github.com/Ramot-systems-inc/Bluz/blob/dec51316c7096013cbb2c39bec3d45ad88ebd7ad/ui/src/api-shared/types/gantt/reload.ts#L118)

Counts of what was actually written (all zero on a dry run).

***

### applied

> **applied**: `boolean`

Defined in: [ui/src/api-shared/types/gantt/reload.ts:115](https://github.com/Ramot-systems-inc/Bluz/blob/dec51316c7096013cbb2c39bec3d45ad88ebd7ad/ui/src/api-shared/types/gantt/reload.ts#L115)

False for a dry run — the diff is a proposal, nothing was written.

***

### createdCourses

> **createdCourses**: `object`[]

Defined in: [ui/src/api-shared/types/gantt/reload.ts:124](https://github.com/Ramot-systems-inc/Bluz/blob/dec51316c7096013cbb2c39bec3d45ad88ebd7ad/ui/src/api-shared/types/gantt/reload.ts#L124)

Courses newly created for shuffles introduced since the cut.

#### id

> **id**: `string`

#### name

> **name**: `string`

***

### diff

> **diff**: [`ReloadDiff`](ReloadDiff.md)

Defined in: [ui/src/api-shared/types/gantt/reload.ts:116](https://github.com/Ramot-systems-inc/Bluz/blob/dec51316c7096013cbb2c39bec3d45ad88ebd7ad/ui/src/api-shared/types/gantt/reload.ts#L116)

***

### hiveSubjectsUnavailable

> **hiveSubjectsUnavailable**: `boolean`

Defined in: [ui/src/api-shared/types/gantt/reload.ts:130](https://github.com/Ramot-systems-inc/Bluz/blob/dec51316c7096013cbb2c39bec3d45ad88ebd7ad/ui/src/api-shared/types/gantt/reload.ts#L130)

True when Hive could not supply the module → subject map for this run and
events were left without their subject (and color) as a result (#662).
A later reload, once Hive is reachable, repairs them.

***

### removedEvents

> **removedEvents**: `number`

Defined in: [ui/src/api-shared/types/gantt/reload.ts:120](https://github.com/Ramot-systems-inc/Bluz/blob/dec51316c7096013cbb2c39bec3d45ad88ebd7ad/ui/src/api-shared/types/gantt/reload.ts#L120)

***

### skippedConflicts

> **skippedConflicts**: `number`

Defined in: [ui/src/api-shared/types/gantt/reload.ts:122](https://github.com/Ramot-systems-inc/Bluz/blob/dec51316c7096013cbb2c39bec3d45ad88ebd7ad/ui/src/api-shared/types/gantt/reload.ts#L122)

Conflicts left untouched because the user did not override them.

***

### updatedEvents

> **updatedEvents**: `number`

Defined in: [ui/src/api-shared/types/gantt/reload.ts:119](https://github.com/Ramot-systems-inc/Bluz/blob/dec51316c7096013cbb2c39bec3d45ad88ebd7ad/ui/src/api-shared/types/gantt/reload.ts#L119)
