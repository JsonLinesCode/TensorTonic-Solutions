# Head and Tail Operations

Reading the beginning and end of a table is a quick way to check that a file loaded as expected. A time log might start at midnight and end partway through the day. The two ends can reveal that gap without requiring you to inspect every entry.

## Both ends follow the existing order

A log contains five event IDs in arrival order, 41, 17, 32, 26 and 53. The first two events are 41 and 17. The final two are 26 and 53, with 26 still appearing first in that pair.

The IDs need not increase with time. Sorting them would answer a different question about the smallest and largest identifiers. The same applies to dates if the log arrived out of chronological order.

## The two selections can overlap

With five rows and a window of three, the leading window covers positions 1 through 3 when counting from one. The trailing window covers positions 3 through 5. Event 32 belongs to both windows. Each selection has three complete records, so every other field for event 32 must appear in both places too.

A window as large as the table gives two identical views of its contents.

## Common mistakes to avoid

- **Reading backward from the end** reverses the final records.
- **Removing shared rows** shortens one window whenever the two overlap.
- **Selecting one column first** leaves the other details of each record behind.