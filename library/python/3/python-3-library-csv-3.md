---
title: "csv — CSV file reading and writing: Module contents (cont. 3)"
category: 3
audience: agent
tags: ["python"]
source_url: https://docs.python.org/3/library/csv.html
last_reviewed: 2026-11-25
verified_against: "docs.python.org 3 3.15.0 2026-10-12"
task: "Use csv — CSV file reading and writing: Module contents (cont. 3)."
relates_to:
  - by-subject/python/3/python-3-library-csv.md
  - by-subject/python/3/python-3-library-csv-2.md
  - by-subject/python/3/python-3-library-csv-4.md
---

# csv — CSV file reading and writing

> Source: https://docs.python.org/3/library/csv.html · Verified against: docs.python.org 3 3.15.0 2026-10-12 · Last reviewed: 2026-11-25 · Task: Use csv — CSV file reading and writing: Module contents (cont. 3).

## Module contents (cont. 3)

If a row has more fields than fieldnames, the remaining data is put in a list and stored with the fieldname specified by restkey (which defaults to None). If a non-blank row has fewer fields than fieldnames, the missing values are filled-in with the value of restval (which defaults to None).

All other optional or keyword arguments are passed to the underlying reader instance.

If the argument passed to fieldnames is an iterator, it will be coerced to a [list](https://docs.python.org/3/builtins/stdtypes.html#list).

Changed in version 3.6: Returned rows are now of type OrderedDict.

Changed in version 3.8: Returned rows are now of type [dict](https://docs.python.org/3/builtins/stdtypes.html#dict).

A short usage example:

```
>>> import csv
>>> with open('names.csv', newline='') as csvfile:
...     reader = csv.DictReader(csvfile)
...     for row in reader:
...         print(row['first_name'], row['last_name'])
...
Eric Idle
John Cleese

>>> print(row)
{'first_name': 'John', 'last_name': 'Cleese'}

```

where names.csv contains:

```
first_name,last_name
Eric,Idle
John,Cleese

```

     class csv.DictWriter(f, fieldnames, restval='', extrasaction='raise', dialect='excel', *args, **kwds)

## Module contents (cont. 4)

Create an object which operates like a regular writer but maps dictionaries onto output rows. The fieldnames parameter is a [sequence](https://docs.python.org/3/library/collections.abc.html#module-collections.abc) of keys that identify the order in which values in the dictionary passed to the writerow() method are written to file f. The optional restval parameter specifies the value to be written if the dictionary is missing a key in fieldnames. If the dictionary passed to the writerow() method contains a key not found in fieldnames, the optional extrasaction parameter indicates what action to take. If it is set to 'raise', the default value, a [ValueError](https://docs.python.org/3/builtins/exceptions.html#ValueError) is raised. If it is set to 'ignore', extra values in the dictionary are ignored. Any other optional or keyword arguments are passed to the underlying writer instance.

Note that unlike the DictReader class, the fieldnames parameter of the DictWriter class is not optional.

If the argument passed to fieldnames is an iterator, it will be coerced to a [list](https://docs.python.org/3/builtins/stdtypes.html#list).

A short usage example:

```
import csv

with open('names.csv', 'w', newline='') as csvfile:
    fieldnames = ['first_name', 'last_name']
    writer = csv.DictWriter(csvfile, fieldnames=fieldnames)

    writer.writeheader()
    writer.writerow({'first_name': 'Baked', 'last_name': 'Beans'})
    writer.writerow({'first_name': 'Lovely', 'last_name': 'Spam'})
    writer.writerow({'first_name': 'Wonderful', 'last_name': 'Spam'})

```

which writes names.csv containing:

```
first_name,last_name
Baked,Beans
Lovely,Spam
Wonderful,Spam

```

     class csv.Dialect
