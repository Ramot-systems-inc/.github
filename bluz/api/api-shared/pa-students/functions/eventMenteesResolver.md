[**TypeDoc API**](../../../index.md)

***

[TypeDoc API](../../../index.md) / [api-shared/pa-students](../index.md) / eventMenteesResolver

# Function: eventMenteesResolver()

> **eventMenteesResolver**(`courses`, `groups`, `users`): (`instructorId`, `event`) => `number`[]

Defined in: [ui/src/api-shared/pa-students.ts:71](https://github.com/Ramot-systems-inc/Bluz/blob/a42e09613a592a44f64e725b03db997b5441cc54/ui/src/api-shared/pa-students.ts#L71)

Resolver for which of an instructor's students attend an event, by the
same rule as `paCandidateStudents`. Each event's Hive groups resolve once
and are reused for every instructor asked about. The PiP's פ"א coverage
and the calendar's PA view both use it, so they agree on which windows
matter to a commander.

## Parameters

### courses

`Pick`\<[`Course`](../../types/course/type-aliases/Course.md), `"id"` \| `"name"` \| `"parentId"` \| `"hiveClassId"`\>[]

Bluz courses (the event's courses expand to their subtree).

### groups

`Class`[]

Hive student groups.

### users

`Record`\<`number`, `CourseUser`\>

Every Hive user, by id.

## Returns

`(instructorId, event) => student ids`.

(`instructorId`, `event`) => `number`[]
