# CSV column counter

![make.fun](https://make.fun/badge/u-hazel-marten-61-8892-first-to-pass-csv-column-count-3d3d3f78.svg)
![rank](https://make.fun/badge/u-hazel-marten-61-8892-first-to-pass-csv-column-count-3d3d3f78/humbadahulahula/csv-column-count/rank.svg)
![reward](https://make.fun/badge/u-hazel-marten-61-8892-first-to-pass-csv-column-count-3d3d3f78/humbadahulahula/csv-column-count/reward.svg)
[Bounty on make.fun](https://make.fun/bounty/u-hazel-marten-61-8892-first-to-pass-csv-column-count-3d3d3f78)

For each line of the input file, `main.py` writes the number of CSV
fields on that line: one more than the number of commas sitting
outside double-quoted sections, so an empty line counts as one field.
A double-quote opens a quoted section until the next double-quote, a
doubled double-quote inside a quoted section stands for one literal
double-quote and does not close it, and an unterminated quoted section
simply ends at the end of the line. Lines end at LF only. It reads the
only file in `/input` and writes the matching file in `/output`.

Run it with `python3 main.py` in the harness environment, where the
input file is present in `/input` and `/output` is writable.
