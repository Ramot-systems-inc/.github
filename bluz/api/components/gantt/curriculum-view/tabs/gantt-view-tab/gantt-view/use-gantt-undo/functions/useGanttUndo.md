[**TypeDoc API**](../../../../../../../../index.md)

***

[TypeDoc API](../../../../../../../../index.md) / [components/gantt/curriculum-view/tabs/gantt-view-tab/gantt-view/use-gantt-undo](../index.md) / useGanttUndo

# Function: useGanttUndo()

> **useGanttUndo**(): `object`

Defined in: [ui/src/components/gantt/curriculum-view/tabs/gantt-view-tab/gantt-view/use-gantt-undo.tsx:75](https://github.com/Ramot-systems-inc/Bluz/blob/dec51316c7096013cbb2c39bec3d45ad88ebd7ad/ui/src/components/gantt/curriculum-view/tabs/gantt-view-tab/gantt-view/use-gantt-undo.tsx#L75)

## Returns

### commit

> **commit**: (`entry`) => `void`

Records a just-committed action and confirms it with a snackbar whose
"בטל" button undoes it — the visible counterpart of Ctrl+Z (#809, #810).

#### Parameters

##### entry

[`UndoEntry`](../type-aliases/UndoEntry.md)

#### Returns

`void`

### handleRedo

> **handleRedo**: () => `Promise`\<`void`\>

#### Returns

`Promise`\<`void`\>

### handleUndo

> **handleUndo**: () => `Promise`\<`void`\>

#### Returns

`Promise`\<`void`\>

### pushUndo

> **pushUndo**: (`entry`) => `void`

#### Parameters

##### entry

[`UndoEntry`](../type-aliases/UndoEntry.md)

#### Returns

`void`
