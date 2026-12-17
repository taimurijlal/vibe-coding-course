---
name: csv-summariser
description: Summarise a CSV file - row count, column names, and min/max/mean for numeric columns. Use when the user asks for a quick overview of a CSV.
---

# CSV summariser

Run `python3 scripts/summarise.py <file.csv>` and report the output to the user in a short table.
If the file has more than 50 columns, only summarise the first 50 and say so.
