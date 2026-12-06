[**TypeDoc API**](../../../../index.md)

***

[TypeDoc API](../../../../index.md) / [components/base/CalendarFilterProvider](../index.md) / CalendarFiltersContextState

# Type Alias: CalendarFiltersContextState

> **CalendarFiltersContextState** = `object`

Defined in: [ui/src/components/base/CalendarFilterProvider.tsx:78](https://github.com/Ramot-systems-inc/Bluz/blob/dec51316c7096013cbb2c39bec3d45ad88ebd7ad/ui/src/components/base/CalendarFilterProvider.tsx#L78)

## Properties

### clearFilters

> **clearFilters**: () => `void`

Defined in: [ui/src/components/base/CalendarFilterProvider.tsx:151](https://github.com/Ramot-systems-inc/Bluz/blob/dec51316c7096013cbb2c39bec3d45ad88ebd7ad/ui/src/components/base/CalendarFilterProvider.tsx#L151)

Resets every filter to its default, showing the full calendar again.

#### Returns

`void`

***

### default

> **default**: `boolean`

Defined in: [ui/src/components/base/CalendarFilterProvider.tsx:79](https://github.com/Ramot-systems-inc/Bluz/blob/dec51316c7096013cbb2c39bec3d45ad88ebd7ad/ui/src/components/base/CalendarFilterProvider.tsx#L79)

***

### eventFilteredOpacity

> **eventFilteredOpacity**: (`event`) => `number`

Defined in: [ui/src/components/base/CalendarFilterProvider.tsx:146](https://github.com/Ramot-systems-inc/Bluz/blob/dec51316c7096013cbb2c39bec3d45ad88ebd7ad/ui/src/components/base/CalendarFilterProvider.tsx#L146)

#### Parameters

##### event

[`Event`](../../../../api-shared/types/event/type-aliases/Event.md)

#### Returns

`number`

***

### filteredCourses

> **filteredCourses**: [`CourseId`](../../../../api-shared/types/course/type-aliases/CourseId.md)[]

Defined in: [ui/src/components/base/CalendarFilterProvider.tsx:82](https://github.com/Ramot-systems-inc/Bluz/blob/dec51316c7096013cbb2c39bec3d45ad88ebd7ad/ui/src/components/base/CalendarFilterProvider.tsx#L82)

***

### filteredInstructors

> **filteredInstructors**: `number`[]

Defined in: [ui/src/components/base/CalendarFilterProvider.tsx:80](https://github.com/Ramot-systems-inc/Bluz/blob/dec51316c7096013cbb2c39bec3d45ad88ebd7ad/ui/src/components/base/CalendarFilterProvider.tsx#L80)

***

### filteredRooms

> **filteredRooms**: `string`[]

Defined in: [ui/src/components/base/CalendarFilterProvider.tsx:92](https://github.com/Ramot-systems-inc/Bluz/blob/dec51316c7096013cbb2c39bec3d45ad88ebd7ad/ui/src/components/base/CalendarFilterProvider.tsx#L92)

Room resource keys to show; empty shows every room (#1018).

***

### hasActiveFilters

> **hasActiveFilters**: `boolean`

Defined in: [ui/src/components/base/CalendarFilterProvider.tsx:149](https://github.com/Ramot-systems-inc/Bluz/blob/dec51316c7096013cbb2c39bec3d45ad88ebd7ad/ui/src/components/base/CalendarFilterProvider.tsx#L149)

True when any filter is narrowing the calendar.

***

### setFilteredCourses

> **setFilteredCourses**: `Dispatch`\<`SetStateAction`\<[`CourseId`](../../../../api-shared/types/course/type-aliases/CourseId.md)[]\>\>

Defined in: [ui/src/components/base/CalendarFilterProvider.tsx:83](https://github.com/Ramot-systems-inc/Bluz/blob/dec51316c7096013cbb2c39bec3d45ad88ebd7ad/ui/src/components/base/CalendarFilterProvider.tsx#L83)

***

### setFilteredInstructors

> **setFilteredInstructors**: `Dispatch`\<`SetStateAction`\<`number`[]\>\>

Defined in: [ui/src/components/base/CalendarFilterProvider.tsx:81](https://github.com/Ramot-systems-inc/Bluz/blob/dec51316c7096013cbb2c39bec3d45ad88ebd7ad/ui/src/components/base/CalendarFilterProvider.tsx#L81)

***

### setFilteredRooms

> **setFilteredRooms**: `Dispatch`\<`SetStateAction`\<`string`[]\>\>

Defined in: [ui/src/components/base/CalendarFilterProvider.tsx:93](https://github.com/Ramot-systems-inc/Bluz/blob/dec51316c7096013cbb2c39bec3d45ad88ebd7ad/ui/src/components/base/CalendarFilterProvider.tsx#L93)

***

### setShowHiddenEvents

> **setShowHiddenEvents**: (`show`) => `void`

Defined in: [ui/src/components/base/CalendarFilterProvider.tsx:129](https://github.com/Ramot-systems-inc/Bluz/blob/dec51316c7096013cbb2c39bec3d45ad88ebd7ad/ui/src/components/base/CalendarFilterProvider.tsx#L129)

#### Parameters

##### show

`boolean`

#### Returns

`void`

***

### setShowHiveLessonIssues

> **setShowHiveLessonIssues**: `Dispatch`\<`SetStateAction`\<`boolean`\>\>

Defined in: [ui/src/components/base/CalendarFilterProvider.tsx:109](https://github.com/Ramot-systems-inc/Bluz/blob/dec51316c7096013cbb2c39bec3d45ad88ebd7ad/ui/src/components/base/CalendarFilterProvider.tsx#L109)

***

### setShowInstructorsInEditMode

> **setShowInstructorsInEditMode**: `Dispatch`\<`SetStateAction`\<`boolean`\>\>

Defined in: [ui/src/components/base/CalendarFilterProvider.tsx:144](https://github.com/Ramot-systems-inc/Bluz/blob/dec51316c7096013cbb2c39bec3d45ad88ebd7ad/ui/src/components/base/CalendarFilterProvider.tsx#L144)

The opt-in; meaningful only in week edit mode, reset on leaving it.

***

### setShowMisconfigurations

> **setShowMisconfigurations**: `Dispatch`\<`SetStateAction`\<`boolean`\>\>

Defined in: [ui/src/components/base/CalendarFilterProvider.tsx:102](https://github.com/Ramot-systems-inc/Bluz/blob/dec51316c7096013cbb2c39bec3d45ad88ebd7ad/ui/src/components/base/CalendarFilterProvider.tsx#L102)

***

### setShowPAsFor

> **setShowPAsFor**: `Dispatch`\<`SetStateAction`\<[`PaTarget`](PaTarget.md)\>\>

Defined in: [ui/src/components/base/CalendarFilterProvider.tsx:90](https://github.com/Ramot-systems-inc/Bluz/blob/dec51316c7096013cbb2c39bec3d45ad88ebd7ad/ui/src/components/base/CalendarFilterProvider.tsx#L90)

***

### setShowPrayers

> **setShowPrayers**: `Dispatch`\<`SetStateAction`\<`boolean`\>\>

Defined in: [ui/src/components/base/CalendarFilterProvider.tsx:100](https://github.com/Ramot-systems-inc/Bluz/blob/dec51316c7096013cbb2c39bec3d45ad88ebd7ad/ui/src/components/base/CalendarFilterProvider.tsx#L100)

***

### setShowReservationsInEditMode

> **setShowReservationsInEditMode**: `Dispatch`\<`SetStateAction`\<`boolean`\>\>

Defined in: [ui/src/components/base/CalendarFilterProvider.tsx:140](https://github.com/Ramot-systems-inc/Bluz/blob/dec51316c7096013cbb2c39bec3d45ad88ebd7ad/ui/src/components/base/CalendarFilterProvider.tsx#L140)

The opt-in; meaningful only in week edit mode, reset on leaving it.

***

### setShowUnavailabilities

> **setShowUnavailabilities**: `Dispatch`\<`SetStateAction`\<`boolean`\>\>

Defined in: [ui/src/components/base/CalendarFilterProvider.tsx:122](https://github.com/Ramot-systems-inc/Bluz/blob/dec51316c7096013cbb2c39bec3d45ad88ebd7ad/ui/src/components/base/CalendarFilterProvider.tsx#L122)

***

### setShowUnstaffedOnly

> **setShowUnstaffedOnly**: `Dispatch`\<`SetStateAction`\<`boolean`\>\>

Defined in: [ui/src/components/base/CalendarFilterProvider.tsx:115](https://github.com/Ramot-systems-inc/Bluz/blob/dec51316c7096013cbb2c39bec3d45ad88ebd7ad/ui/src/components/base/CalendarFilterProvider.tsx#L115)

***

### setWeekEditMode

> **setWeekEditMode**: (`on`) => `void`

Defined in: [ui/src/components/base/CalendarFilterProvider.tsx:136](https://github.com/Ramot-systems-inc/Bluz/blob/dec51316c7096013cbb2c39bec3d45ad88ebd7ad/ui/src/components/base/CalendarFilterProvider.tsx#L136)

#### Parameters

##### on

`boolean`

#### Returns

`void`

***

### showHiddenEvents

> **showHiddenEvents**: `boolean`

Defined in: [ui/src/components/base/CalendarFilterProvider.tsx:128](https://github.com/Ramot-systems-inc/Bluz/blob/dec51316c7096013cbb2c39bec3d45ad88ebd7ad/ui/src/components/base/CalendarFilterProvider.tsx#L128)

Show events marked hidden (מוסתר) (#1067). On by default, as before;
the choice is remembered in localStorage. Staff-only: students never
see hidden events either way.

***

### showHiveLessonIssues

> **showHiveLessonIssues**: `boolean`

Defined in: [ui/src/components/base/CalendarFilterProvider.tsx:108](https://github.com/Ramot-systems-inc/Bluz/blob/dec51316c7096013cbb2c39bec3d45ad88ebd7ad/ui/src/components/base/CalendarFilterProvider.tsx#L108)

Mark events whose Hive lesson is missing or will not reach their
shuffles (#1025). Off by default: a schedule still being built would be
all markers.

***

### showInstructors

> **showInstructors**: `boolean`

Defined in: [ui/src/components/base/CalendarFilterProvider.tsx:142](https://github.com/Ramot-systems-inc/Bluz/blob/dec51316c7096013cbb2c39bec3d45ad88ebd7ad/ui/src/components/base/CalendarFilterProvider.tsx#L142)

Draw instructor chips on tiles: always outside week edit mode, opt-in inside it.

***

### showMisconfigurations

> **showMisconfigurations**: `boolean`

Defined in: [ui/src/components/base/CalendarFilterProvider.tsx:101](https://github.com/Ramot-systems-inc/Bluz/blob/dec51316c7096013cbb2c39bec3d45ad88ebd7ad/ui/src/components/base/CalendarFilterProvider.tsx#L101)

***

### showPAsFor

> **showPAsFor**: [`PaTarget`](PaTarget.md)

Defined in: [ui/src/components/base/CalendarFilterProvider.tsx:89](https://github.com/Ramot-systems-inc/Bluz/blob/dec51316c7096013cbb2c39bec3d45ad88ebd7ad/ui/src/components/base/CalendarFilterProvider.tsx#L89)

The פ"א view: off (`null`), one instructor's windows (their Hive id),
dimming the slots they are busy in — the default, see
`usePaWindowsToggle` — or every PA window with no dimming (`"all"`).

***

### showPrayers

> **showPrayers**: `boolean`

Defined in: [ui/src/components/base/CalendarFilterProvider.tsx:99](https://github.com/Ramot-systems-inc/Bluz/blob/dec51316c7096013cbb2c39bec3d45ad88ebd7ad/ui/src/components/base/CalendarFilterProvider.tsx#L99)

Tint the daily prayer windows and the Shabbat window (כניסת שבת → צאת
שבת, #996) light red, and show the hand-made prayer events. Off hides
all three.

***

### showReservations

> **showReservations**: `boolean`

Defined in: [ui/src/components/base/CalendarFilterProvider.tsx:138](https://github.com/Ramot-systems-inc/Bluz/blob/dec51316c7096013cbb2c39bec3d45ad88ebd7ad/ui/src/components/base/CalendarFilterProvider.tsx#L138)

Draw room reservations: always outside week edit mode, opt-in inside it.

***

### showUnavailabilities

> **showUnavailabilities**: `boolean`

Defined in: [ui/src/components/base/CalendarFilterProvider.tsx:121](https://github.com/Ramot-systems-inc/Bluz/blob/dec51316c7096013cbb2c39bec3d45ad88ebd7ad/ui/src/components/base/CalendarFilterProvider.tsx#L121)

Show staff unavailabilities (אי זמינות), in the day view's "אי
זמינויות" column. Off by default: they are planning context, not
schedule.

***

### showUnstaffedOnly

> **showUnstaffedOnly**: `boolean`

Defined in: [ui/src/components/base/CalendarFilterProvider.tsx:114](https://github.com/Ramot-systems-inc/Bluz/blob/dec51316c7096013cbb2c39bec3d45ad88ebd7ad/ui/src/components/base/CalendarFilterProvider.tsx#L114)

Show only events still missing a מבזר (#1029). Prayers and breaks never
take one, so they leave the calendar too.

***

### weekEditMode

> **weekEditMode**: `boolean`

Defined in: [ui/src/components/base/CalendarFilterProvider.tsx:135](https://github.com/Ramot-systems-inc/Bluz/blob/dec51316c7096013cbb2c39bec3d45ad88ebd7ad/ui/src/components/base/CalendarFilterProvider.tsx#L135)

Week edit mode: a working view for building the week. Room reservations
(שריון כיתה) become opt-in, instructor chips leave the tiles, and the
parked panel opens while it lasts.
