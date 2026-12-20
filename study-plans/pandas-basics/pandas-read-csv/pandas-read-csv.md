# Create DataFrame from Dict

A shop records the names of three items in one list and the number in stock in another. The second quantity belongs to the second item. A **DataFrame** makes that relationship visible by placing the two entries on the same row.

## How columns become records

Each key in a dictionary gives a column its label. The values under that key run down the column. The item list contains pen, pad and clip, while the stock list contains 8, 3 and 12.

| Item | Stock |
| --- | --- |
| pen | 8 |
| pad | 3 |
| clip | 12 |

Reading across the middle row tells you that three pads are in stock. Sorting the two lists independently would break that relationship, even if the table still looked tidy.

## The dimensions of the table

The **shape** records rows first and columns second. Here the three positions in each list give three rows. The two keys give two columns. The labels above the table and the row numbers pandas supplies sit outside those dimensions.

With plain lists, every column needs the same number of entries. If the stock list ended after 3, pandas would have no way to know which item lacked a count. An explicit missing entry would identify the gap. The inputs in this exercise already have equal lengths.

## Common mistakes to avoid

- **Reading each list as a row** turns the two fields into two separate records.
- **Alphabetizing column names** loses the arrangement supplied by the dictionary.
- **Counting the row numbers as data** adds a column the shop never recorded.