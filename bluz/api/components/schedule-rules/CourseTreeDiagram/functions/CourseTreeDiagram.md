[**TypeDoc API**](../../../../index.md)

***

[TypeDoc API](../../../../index.md) / [components/schedule-rules/CourseTreeDiagram](../index.md) / CourseTreeDiagram

# Function: CourseTreeDiagram()

> **CourseTreeDiagram**(): `Element`

Defined in: [ui/src/components/schedule-rules/CourseTreeDiagram.tsx:26](https://github.com/Ramot-systems-inc/Bluz/blob/a42e09613a592a44f64e725b03db997b5441cc54/ui/src/components/schedule-rules/CourseTreeDiagram.tsx#L26)

R-53: the course tree. Every student is in Bis90 and in at most one of the
exclusive courses, so their separate syllabuses never constrain each other.
Syllabus membership wins over the tree: a syllabus Apollo and Mivtzar share
has a mix of both courses' shuffles, and those all align.

## Returns

`Element`
