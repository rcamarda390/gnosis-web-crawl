---
title: "csv — CSV file reading and writing: Module contents (cont. 1)"
category: 3
audience: agent
tags: ["python"]
source_url: https://docs.python.org/3/library/csv.html
last_reviewed: 2026-11-25
verified_against: "docs.python.org 3 3.15.0 2026-10-12"
task: "Use csv — CSV file reading and writing: Module contents (cont. 1)."
relates_to:
  - by-subject/python/3/python-3-library-csv.md
  - by-subject/python/3/python-3-library-csv-3.md
---

# csv — CSV file reading and writing

> Source: https://docs.python.org/3/library/csv.html · Verified against: docs.python.org 3 3.15.0 2026-10-12 · Last reviewed: 2026-11-25 · Task: Use csv — CSV file reading and writing: Module contents (cont. 1).

## Module contents (cont. 1)

Return a writer object responsible for converting the user’s data into delimited strings on the given file-like object. csvfile can be any object with a [write()](by-subject/python/3/python-3-library-io.md) method. If csvfile is a file object, it should be opened with newline='' . An optional dialect parameter can be given which is used to define a set of parameters specific to a particular CSV dialect. It may be an instance of a subclass of the Dialect class or one of the strings returned by the list_dialects() function. The other optional fmtparams keyword arguments can be given to override individual formatting parameters in the current dialect. For full details about dialects and formatting parameters, see the Dialects and formatting parameters section. To make it as easy as possible to interface with modules which implement the DB API, the value [None](https://docs.python.org/3/builtins/constants.html#None) is written as the empty string. While this isn’t a reversible transformation, it makes it easier to dump SQL NULL data values to CSV files without preprocessing the data returned from a cursor.fetch* call. All other non-string data are stringified with [str()](https://docs.python.org/3/builtins/stdtypes.html#str) before being written.

A short usage example:

```
import csv
with open('eggs.csv', 'w', newline='') as csvfile:
    spamwriter = csv.writer(csvfile, delimiter=' ',
                            quotechar='|', quoting=csv.QUOTE_MINIMAL)
    spamwriter.writerow(['Spam'] * 5 + ['Baked Beans'])
    spamwriter.writerow(['Spam', 'Lovely Spam', 'Wonderful Spam'])

```

which writes eggs.csv containing:

```
Spam Spam Spam Spam Spam |Baked Beans|
Spam |Lovely Spam| |Wonderful Spam|

```

     csv.register_dialect(name, /, dialect='excel', **fmtparams)

## Module contents (cont. 2)

Associate dialect with name. name must be a string. The dialect can be specified either by passing a sub-class of Dialect, or by fmtparams keyword arguments, or both, with keyword arguments overriding parameters of the dialect. For full details about dialects and formatting parameters, see section Dialects and formatting parameters.    csv.unregister_dialect(name)

Delete the dialect associated with name from the dialect registry. An Error is raised if name is not a registered dialect name.    csv.get_dialect(name)

Return the dialect associated with name. An Error is raised if name is not a registered dialect name. This function returns an immutable Dialect.    csv.list_dialects()

Return the names of all registered dialects.    csv.field_size_limit()  csv.field_size_limit(new_limit)

Returns the current maximum field size allowed by the parser. If new_limit is given, this becomes the new limit.

The csv module defines the following classes:   class csv.DictReader(f, fieldnames=None, restkey=None, restval=None, dialect='excel', *args, **kwds)

Create an object that operates like a regular reader but maps the information in each row to a [dict](https://docs.python.org/3/builtins/stdtypes.html#dict) whose keys are given by the optional fieldnames parameter.

The fieldnames parameter is a [sequence](https://docs.python.org/3/glossary.html#term-sequence). If fieldnames is omitted, the values in the first row of file f will be used as the fieldnames and will be omitted from the results. If fieldnames is provided, they will be used and the first row will be included in the results. Regardless of how the fieldnames are determined, the dictionary preserves their original ordering.
