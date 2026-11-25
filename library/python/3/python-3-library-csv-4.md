---
title: "csv — CSV file reading and writing: Module contents (cont. 5)"
category: 3
audience: agent
tags: ["python"]
source_url: https://docs.python.org/3/library/csv.html
last_reviewed: 2026-11-25
verified_against: "docs.python.org 3 3.15.0 2026-10-12"
task: "Use csv — CSV file reading and writing: Module contents (cont. 5)."
relates_to:
  - by-subject/python/3/python-3-library-csv.md
  - by-subject/python/3/python-3-library-csv-3.md
  - by-subject/python/3/python-3-library-csv-5.md
---

# csv — CSV file reading and writing

> Source: https://docs.python.org/3/library/csv.html · Verified against: docs.python.org 3 3.15.0 2026-10-12 · Last reviewed: 2026-11-25 · Task: Use csv — CSV file reading and writing: Module contents (cont. 5).

## Module contents (cont. 5)

The Dialect class is a container class whose attributes contain information for how to handle doublequotes, whitespace, delimiters, etc. Due to the lack of a strict CSV specification, different applications produce subtly different CSV data. Dialect instances define how reader and writer instances behave.

All available Dialect names are returned by list_dialects(), and they can be registered with specific reader and writer classes through their initializer (__init__) functions like this:

```
import csv

with open('students.csv', 'w', newline='') as csvfile:
    writer = csv.writer(csvfile, dialect='unix')

```

     class csv.excel

The excel class defines the usual properties of an Excel-generated CSV file. It is registered with the dialect name 'excel'.    class csv.excel_tab

The excel_tab class defines the usual properties of an Excel-generated TAB-delimited file. It is registered with the dialect name 'excel-tab'.    class csv.unix_dialect

The unix_dialect class defines the usual properties of a CSV file generated on UNIX systems, i.e. using '\n' as line terminator and quoting all fields. It is registered with the dialect name 'unix'.

Added in version 3.2.     class csv.Sniffer

The Sniffer class is used to deduce the format of a CSV file.

The Sniffer class provides two methods:   sniff(sample, delimiters=None)

Analyze the given sample and return a Dialect subclass reflecting the parameters found. If the optional delimiters parameter is given, it is interpreted as a string containing possible valid delimiter characters.

If several delimiters fit the sample equally well — for example if both ',' and ';' split every row consistently — the delimiters listed in the preferred attribute are preferred, in that order, no matter how many times each of them occurs.    has_header(sample)

## Module contents (cont. 6)

Analyze the sample text (presumed to be in CSV format) and return [True](https://docs.python.org/3/builtins/constants.html#True) if the first row appears to be a series of column headers. Inspecting each column, one of two key criteria will be considered to estimate if the sample contains a header:
- the second through n-th rows contain numeric values
- the second through n-th rows contain strings where at least one value’s length differs from that of the putative header of that column.

Twenty-one rows after the header are sampled; if more than half of the columns + rows meet the criteria, [True](https://docs.python.org/3/builtins/constants.html#True) is returned.

Note

This method is a rough heuristic and may produce both false positives and negatives.

The Sniffer class has the following attribute:   preferred

The list of the delimiters preferred for breaking ties, in the order of preference. It can be modified. Its initial value is [',', '\t', ';', ' ', ':'].

An example for Sniffer use:

```
with open('example.csv', newline='') as csvfile:
    dialect = csv.Sniffer().sniff(csvfile.read(1024))
    csvfile.seek(0)
    reader = csv.reader(csvfile, dialect)
    # ... process CSV file contents here ...

```

The csv module defines the following constants:   csv.QUOTE_ALL

Instructs writer objects to quote all fields.    csv.QUOTE_MINIMAL

Instructs writer objects to only quote those fields which contain special characters such as delimiter, quotechar, '\r', '\n' or any of the characters in lineterminator. If doublequote is [False](https://docs.python.org/3/builtins/constants.html#False) and escapechar is set, the quotechar is escaped instead of causing the field to be quoted.    csv.QUOTE_NONNUMERIC

Instructs writer objects to quote all non-numeric fields.

Instructs reader objects to convert all non-quoted fields to type [float](https://docs.python.org/3/builtins/functions.html#float).

Note
