[**TypeDoc API**](../../../../../index.md)

***

[TypeDoc API](../../../../../index.md) / [components/app-onboarding/schedule/use-schedule-tours](../index.md) / useScheduleTours

# Function: useScheduleTours()

> **useScheduleTours**(`__namedParameters`): `void`

Defined in: [ui/src/components/app-onboarding/schedule/use-schedule-tours.tsx:22](https://github.com/Ramot-systems-inc/Bluz/blob/63296521214ae826e0ff098268bd95bd2448c9ff/ui/src/components/app-onboarding/schedule/use-schedule-tours.tsx#L22)

Registers every schedule tutorial (#986) for as long as the screen is
mounted: the intro, which runs by itself on the first visit, and one tour
per task, run from the help panel or the palette.

Built in one `useMemo`, since `useTour` needs referentially stable tours, and
registered in `SCHEDULE_TUTORIAL_LIST` order, which is the order the help
panel lists them in.

## Parameters

### \_\_namedParameters

[`ScheduleTourDeps`](../../tours/types/type-aliases/ScheduleTourDeps.md)

## Returns

`void`
