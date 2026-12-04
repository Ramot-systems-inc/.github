[**TypeDoc API**](../../../../../index.md)

***

[TypeDoc API](../../../../../index.md) / [components/app-onboarding/gantt/use-gantt-tour](../index.md) / useGanttTour

# Function: useGanttTour()

> **useGanttTour**(`setSelectedTabIndex`): `void`

Defined in: [ui/src/components/app-onboarding/gantt/use-gantt-tour.tsx:29](https://github.com/Ramot-systems-inc/Bluz/blob/63296521214ae826e0ff098268bd95bd2448c9ff/ui/src/components/app-onboarding/gantt/use-gantt-tour.tsx#L29)

The first-run walkthrough of the gantt screen (#659).

Five concepts, in the order a planner meets them: what a gantt *is*, where
the content lives, how weeks bound it, what the preview shows, and what
cutting to the schedule does and does not touch. The last one is the reason
the tour exists — new users would not risk cutting because nothing told them
it neither overwrites nor deletes what is already on the schedule.

Registered by the component that owns the tab state, since the tour drives
the tabs as it goes.

## Parameters

### setSelectedTabIndex

`Dispatch`\<`SetStateAction`\<`number`\>\>

## Returns

`void`
