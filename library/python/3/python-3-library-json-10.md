---
title: "json — JSON encoder and decoder: Command-line interface"
category: 3
audience: agent
tags: ["python"]
source_url: https://docs.python.org/3/library/json.html
last_reviewed: 2026-11-25
verified_against: "docs.python.org 3 3.15.2 2026-11-25"
task: "Use json — JSON encoder and decoder: Command-line interface."
relates_to:
  - by-subject/python/3/python-3-library-json.md
  - by-subject/python/3/python-3-library-json-9.md
---

# json — JSON encoder and decoder

> Source: https://docs.python.org/3/library/json.html · Verified against: docs.python.org 3 3.15.2 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use json — JSON encoder and decoder: Command-line interface.

## Command-line interface

Source code: [Lib/json/tool.py](https://github.com/python/cpython/tree/3.15/Lib/json/tool.py)

The json module can be invoked as a script via python -m json to validate and pretty-print JSON objects. The json.tool submodule implements this interface.

If the optional infile and outfile arguments are not specified, [sys.stdin](by-subject/python/3/python-3-library-sys.md) and [sys.stdout](by-subject/python/3/python-3-library-sys.md) will be used respectively:

```
$ echo '{"json": "obj"}' | python -m json
{
    "json": "obj"
}
$ echo '{1.2:3.4}' | python -m json
Expecting property name enclosed in double quotes: line 1 column 2 (char 1)

```

Changed in version 3.5: The output is now in the same order as the input. Use the --sort-keys option to sort the output of dictionaries alphabetically by key.

Changed in version 3.14: The json module may now be directly executed as python -m json. For backwards compatibility, invoking the CLI as python -m json.tool remains supported.

## Command-line options   infile

The JSON file to be validated or pretty-printed:

```
$ python -m json mp_films.json
[
    {
        "title": "And Now for Something Completely Different",
        "year": 1971
    },
    {
        "title": "Monty Python and the Holy Grail",
        "year": 1975
    }
]

```

If infile is not specified, read from [sys.stdin](by-subject/python/3/python-3-library-sys.md).    outfile

Write the output of the infile to the given outfile. Otherwise, write it to [sys.stdout](by-subject/python/3/python-3-library-sys.md).    --sort-keys

Sort the output of dictionaries alphabetically by key.

Added in version 3.5.     --no-ensure-ascii

Disable escaping of non-ascii characters, see json.dumps() for more information.

Added in version 3.9.     --json-lines

Parse every input line as separate JSON object.

Added in version 3.8.     --indent, --tab, --no-indent, --compact

Mutually exclusive options for whitespace control.

Added in version 3.9.     -h, --help

Show the help message.

Footnotes    [1]

As noted in [the errata for RFC 7159](https://www.rfc-editor.org/errata_search.php?rfc=7159), JSON permits literal U+2028 (LINE SEPARATOR) and U+2029 (PARAGRAPH SEPARATOR) characters in strings, whereas JavaScript (as of ECMAScript Edition 5.1) does not.
