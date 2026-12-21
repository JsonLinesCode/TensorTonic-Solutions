# Handle Missing Values

A rain gauge can record zero on a dry day or fail to send a reading. A zero is an observation. A missing entry means the measurement is unknown. Filling both with the same number would erase that distinction.

## A count records what was missing

Consider two gauges over three days.

| Day | East | West |
| --- | --- | --- |
| Mon | 0 | missing |
| Tue | missing | 5 |
| Wed | 2 | missing |

East has one gap and West has two. If the agreed replacement is 4, the East readings become 0, 4, 2 and the West readings become 4, 5, 4. Both columns are now complete. Looking only at the filled values would give a missing count of zero for each, hiding the different reliability of the gauges.

## Missingness is a separate property

Pandas recognizes several representations of missing data, including None and numeric NaN. A test for missingness produces a yes or no decision at each cell. Counting those decisions vertically gives one total per gauge. A complete column still has a meaningful total of zero.

## The choice of fill changes the interpretation

A fixed replacement treats all gaps alike. **Forward filling** carries the most recent reading down its own column, so Monday’s missing West reading has no earlier value to borrow. Removing rows with any gap would discard all three days, including their valid measurements. These choices answer different questions about what a gap means.

## Common mistakes to avoid

- **Treating zero as missing** changes a genuine dry-day reading.
- **Counting after filling** loses the original pattern of gaps.
- **Omitting a complete column** leaves the reader unable to distinguish zero missing entries from an unchecked field.