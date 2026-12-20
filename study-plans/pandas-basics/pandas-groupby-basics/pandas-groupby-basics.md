# GroupBy Basics

A café records one row per sale, with the counter name and the number of drinks sold. To compare counters, the café needs a summary of the sales belonging to each counter. A **group** collects the rows that share a label, even when they arrive far apart.

## Each statistic answers a different question

The sales arrive in this order.

| Counter | Drinks |
| --- | --- |
| Patio | 2 |
| Hall | 7 |
| Patio | 6 |

Patio has two sales and eight drinks, giving a mean of four drinks per sale. Hall has one sale, so its total and mean both equal seven. Hall has the larger average even though Patio sold more drinks overall.

A count of sales answers how many measurements contributed. A sum answers how much they contributed together. The denominator of each mean belongs to that same group.

## The shape depends on the question

A summary has one entry per counter for each statistic. Read by statistic, the totals associate Patio with 8 and Hall with 7. The counts associate the same labels with 2 and 1.

A **group transform** brings a summary back to each original row. Attaching the counter mean to every sale would give 4, 7, 4 in arrival order. That longer result is useful for comparing a sale with its counter’s average.

## Which rows contribute

The measurements here are complete. With missing data, group size includes every row while a count of observed measurements skips gaps. Missing group labels are a separate choice. Pandas normally excludes them from grouping unless asked to retain a group for them.

## Common mistakes to avoid

- **Dividing by the table length** uses other counters’ sales in the denominator.
- **Grouping consecutive runs** separates the two Patio records.
- **Mixing up the dictionary levels** makes looking up a statistic by name fail.