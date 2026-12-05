[**TypeDoc API**](../../../index.md)

***

[TypeDoc API](../../../index.md) / [api-shared/pa-students](../index.md) / menteeIds

# Function: menteeIds()

> **menteeIds**(`instructorId`, `users`): `Set`\<`number`\>

Defined in: [ui/src/api-shared/pa-students.ts:15](https://github.com/Ramot-systems-inc/Bluz/blob/a42e09613a592a44f64e725b03db997b5441cc54/ui/src/api-shared/pa-students.ts#L15)

An instructor's students (Hive mentees). A mentee is listed on either side
in Hive (`mentees` on the instructor, `mentor` on the student), so both
count.

## Parameters

### instructorId

`number`

The instructor whose students are wanted.

### users

`Record`\<`number`, `CourseUser`\>

Every Hive user, by id.

## Returns

`Set`\<`number`\>

Those students' ids, in no particular order.
