[**TypeDoc API**](../../../index.md)

***

[TypeDoc API](../../../index.md) / [api-server/student-clock-skew](../index.md) / CLOCK\_SKEW\_LOG\_INTERVAL\_MS

# Variable: CLOCK\_SKEW\_LOG\_INTERVAL\_MS

> `const` **CLOCK\_SKEW\_LOG\_INTERVAL\_MS**: `number`

Defined in: [ui/src/api-server/student-clock-skew.ts:13](https://github.com/Ramot-systems-inc/Bluz/blob/03e15bdc9ef452c0710356f24d393463e6327b99/ui/src/api-server/student-clock-skew.ts#L13)

At most one clock record per student per hour. A skewed device stays skewed,
and the board refetches every 90s — without this one wound clock would fill
the day's record and the staff tweet channel by itself.
