[**TypeDoc API**](../../../../../index.md)

***

[TypeDoc API](../../../../../index.md) / [app/api/prayers/route](../index.md) / GET

# Variable: GET

> `const` **GET**: `ServerApiPrayerWindowsGet`

Defined in: [ui/src/app/api/prayers/route.ts:25](https://github.com/Ramot-systems-inc/Bluz/blob/a42e09613a592a44f64e725b03db997b5441cc54/ui/src/app/api/prayers/route.ts#L25)

Daily prayer windows (Beer Sheva) for the week containing `?date=YYYY-MM-DD`,
at the prayer times of the week template the week was cut with, lengthened
on Rosh Chodesh, fasts and the like. The schedule draws them as a tint; they
are not events. Read-only, so a past iteration (`?it=`) may be asked too.
