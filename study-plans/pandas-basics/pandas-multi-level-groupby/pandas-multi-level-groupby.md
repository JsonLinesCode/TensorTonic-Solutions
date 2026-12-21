# Multi-Level GroupBy

A repair shop tracks jobs by branch and technician. A technician who works at two branches should have a separate summary at each one. Grouping by branch alone combines different people, while grouping by technician alone combines different locations.

## A combination identifies one group

Consider these job durations in minutes.

| Branch | Tech | Minutes |
| --- | --- | --- |
| West | Jo | 14 |
| East | Jo | 8 |
| West | Li | 6 |
| West | Jo | 10 |

The two West and Jo records belong together. They contribute a total of 24, a count of 2 and a mean of 12. East and Jo contribute a single measurement of 8. West and Li contribute 6.

There are three observed combinations. An East and Li row would imply a group without a recorded job. A complete pivot grid has room for that gap, while a list of observed groups has no such row.

## The order of the labels matters

With Branch first, the ordered groups are East with Jo, West with Jo, then West with Li. The first field determines the main order. Within a tie, the second field decides. A third field would break any remaining ties. Numeric labels follow numeric order, so 2 comes before 10.

Reversing the grouping fields can change the row sequence without changing group membership. The values in every output column must follow the same sequence.

## Keeping the labels with their summaries

Pandas can store a combination of labels in a **multi-level index**. Think of each level as one part of an address. A result containing only the aggregate values would lose the address of each measurement. Bringing the levels into ordinary columns keeps those addresses available when exporting the table.

## Common mistakes to avoid

- **Grouping separately by each field** loses the relationship between labels.
- **Assuming there are always two levels** combines groups that differ in a later field.
- **Sorting label columns independently** can attach a correct number to the wrong group.