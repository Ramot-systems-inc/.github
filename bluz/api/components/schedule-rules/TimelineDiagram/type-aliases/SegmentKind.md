[**TypeDoc API**](../../../../index.md)

***

[TypeDoc API](../../../../index.md) / [components/schedule-rules/TimelineDiagram](../index.md) / SegmentKind

# Type Alias: SegmentKind

> **SegmentKind** = `"absent"` \| `"break"` \| `"exercise"` \| `"forbidden"` \| `"frame"` \| `"free"` \| `"lecture"` \| `"other"`

Defined in: [ui/src/components/schedule-rules/TimelineDiagram.tsx:15](https://github.com/Ramot-systems-inc/Bluz/blob/dec51316c7096013cbb2c39bec3d45ad88ebd7ad/ui/src/components/schedule-rules/TimelineDiagram.tsx#L15)

A small horizontal day timeline for the rules page: lanes (shuffles, rooms,
days) of labelled segments over a clock range. Time runs with the reading
direction, so in RTL it starts on the right — positions are logical
(`insetInlineStart`). Every segment carries its label, so color is never
the only signal.
