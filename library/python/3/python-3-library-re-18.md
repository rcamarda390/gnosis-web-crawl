---
title: "re — Regular expression operations: Checking for a pair (cont. 1)"
category: 3
audience: agent
tags: ["python"]
source_url: https://docs.python.org/3/library/re.html
last_reviewed: 2026-11-25
verified_against: "docs.python.org 3 3.15.2 2026-11-25"
task: "Use re — Regular expression operations: Checking for a pair (cont. 1)."
relates_to:
  - by-subject/python/3/python-3-library-re.md
  - by-subject/python/3/python-3-library-re-17.md
  - by-subject/python/3/python-3-library-re-19.md
---

# re — Regular expression operations

> Source: https://docs.python.org/3/library/re.html · Verified against: docs.python.org 3 3.15.2 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use re — Regular expression operations: Checking for a pair (cont. 1).

## Checking for a pair (cont. 1)

```
>>> pair_re = re.compile(r".*(.).*\1")
>>> pair_re.prefixmatch("717ak").group(1)
'7'

# Error because prefixmatch() returns None, which doesn't have a group() method:
>>> pair_re.prefixmatch("718ak").group(1)
Traceback (most recent call last):
  File "<pyshell#23>", line 1, in <module>
    pair_re.prefixmatch("718ak").group(1)
AttributeError: 'NoneType' object has no attribute 'group'

>>> pair_re.prefixmatch("354aa").group(1)
'a'

```

## Simulating scanf()

Python does not currently have an equivalent to scanf(). Regular expressions are generally more powerful, though also more verbose, than scanf() format strings. The table below offers some more-or-less equivalent mappings between scanf() format tokens and regular expressions.

|  scanf() Token |   Regular Expression |
|  %c |   . |
|  %5c |   .{5} |
|  %d |   [-+]?\d+ |
|  %e, %E, %f, %g |   [-+]?(\d+(\.\d*)?|\.\d+)([eE][-+]?\d+)? |
|  %i |   [-+]?(0[xX][\dA-Fa-f]+|0[0-7]*|\d+) |
|  %o |   [-+]?[0-7]+ |
|  %s |   \S+ |
|  %u |   \d+ |
|  %x, %X |   [-+]?(0[xX])?[\dA-Fa-f]+ |

To extract the filename and numbers from a string like:

```
/usr/sbin/sendmail - 0 errors, 4 warnings

```

you would use a scanf() format like:

```
%s - %d errors, %d warnings

```

The equivalent regular expression would be:

```
(\S+) - (\d+) errors, (\d+) warnings

```

## search() vs. prefixmatch()

Python offers different primitive operations based on regular expressions:
- re.prefixmatch() checks for a match only at the beginning of the string
- re.search() checks for a match anywhere in the string (this is what Perl does by default)
- re.fullmatch() checks for entire string to be a match

For example:

```
>>> re.prefixmatch("c", "abcdef")  # No match
>>> re.search("c", "abcdef")       # Match
<re.Match object; span=(2, 3), match='c'>
>>> re.fullmatch("p.*n", "python") # Match
<re.Match object; span=(0, 6), match='python'>
>>> re.fullmatch("r.*n", "python") # No match

```

Regular expressions beginning with '^' can be used with search() to restrict the match at the beginning of the string:

```
>>> re.prefixmatch("c", "abcdef")  # No match
>>> re.search("^c", "abcdef")      # No match
>>> re.search("^a", "abcdef")      # Match
<re.Match object; span=(0, 1), match='a'>

```

Note however that in MULTILINE mode prefixmatch() only matches at the beginning of the string, whereas using search() with a regular expression beginning with '^' will match at the beginning of each line.

```
>>> re.prefixmatch("X", "A\nB\nX", re.MULTILINE)  # No match
>>> re.search("^X", "A\nB\nX", re.MULTILINE)  # Match
<re.Match object; span=(4, 5), match='X'>

```

## prefixmatch() vs. match()

Why is the match() function and method discouraged in favor of the longer prefixmatch() spelling?

Many other languages have gained regex support libraries since regular expressions were added to Python. However in the most popular of those, they use the term match in their APIs to mean the unanchored behavior provided in Python by search(). Thus use of the plain term match can be unclear to those used to other languages when reading or writing code and not familiar with the Python API’s divergence from what otherwise become the industry norm.

Quoting from the Zen Of Python (python3 -m this): “Explicit is better than implicit”. Anyone reading the name prefixmatch() is likely to understand the intended semantics. When reading match() there remains a seed of doubt about the intended behavior to anyone not already familiar with this old Python gotcha.

We do not plan to remove the older match() name, as it has been used in code for over 30 years. It has been [soft deprecated](https://docs.python.org/3/glossary.html#term-soft-deprecated): code supporting older versions of Python should continue to use match(), while new code should prefer prefixmatch().

Added in version 3.15: prefixmatch()

[Soft deprecated](https://docs.python.org/3/glossary.html#term-soft-deprecated) since version 3.15: match()
