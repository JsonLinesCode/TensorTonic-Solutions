# Drop Duplicates

An order export sometimes repeats a line when two pages overlap. A customer may also place two different orders on the same day. To tell these situations apart, you need to decide which fields establish that two records are equal.

## The whole row defines a match

Consider these records in arrival order.

| Item | Units | Bin |
| --- | --- | --- |
| Tape | 2 | A |
| Tape | 5 | A |
| Glue | 1 | B |
| Tape | 2 | A |

The first two rows share an item and a bin, but their quantities differ. The fourth row matches the first in every field. Its distance from the first occurrence makes no difference.

The retained records are the first three in their original order. Four records became three, so one extra occurrence was removed. The automatically assigned row numbers do not participate in the comparison.

## The matching rule and the survivor are separate choices

Comparing only Item would put all three Tape rows in one group. Keeping the last member of that group would leave Glue followed by the final Tape row. That may suit a log where the latest reading replaces earlier ones, but it loses the distinct order for five units here.

For a group of three identical records, retaining one removes two. Removing all members of repeated groups would instead lose the order entirely.

## Common mistakes to avoid

- **Checking adjacent rows only** misses repeats separated by other records.
- **Deduplicating columns independently** can combine values that never appeared together.
- **Counting repeated groups** understates the number removed when one record occurs more than twice.