---
title: "re — Regular expression operations: Regular expression objects   class re.Pattern"
category: 3
audience: agent
tags: ["python"]
source_url: https://docs.python.org/3/library/re.html
last_reviewed: 2026-11-25
verified_against: "docs.python.org 3 3.15.2 2026-11-25"
task: "Use re — Regular expression operations: Regular expression objects   class re.Pattern."
relates_to:
  - by-subject/python/3/python-3-library-re.md
  - by-subject/python/3/python-3-library-re-13.md
  - by-subject/python/3/python-3-library-re-15.md
---

# re — Regular expression operations

> Source: https://docs.python.org/3/library/re.html · Verified against: docs.python.org 3 3.15.2 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use re — Regular expression operations: Regular expression objects   class re.Pattern.

## Regular expression objects   class re.Pattern

Compiled regular expression object returned by re.compile().

Patterns are [generic](by-subject/python/3/python-3-library-typing.md) over the type of string they handle ([str](https://docs.python.org/3/builtins/stdtypes.html#str) or [bytes](https://docs.python.org/3/builtins/stdtypes.html#bytes)).

Changed in version 3.9: re.Pattern supports [] to indicate a Unicode (str) or bytes pattern. See [Generic Alias Type](https://docs.python.org/3/builtins/stdtypes.html#types-genericalias).     Pattern.search(string[, pos[, endpos] ])

Scan through string looking for the first location where this regular expression produces a match, and return a corresponding Match. Return None if no position in the string matches the pattern; note that this is different from finding a zero-length match at some point in the string.

The optional second parameter pos gives an index in the string where the search is to start; it defaults to 0. This is not completely equivalent to slicing the string; the '^' pattern character matches at the real beginning of the string and at positions just after a newline, but not necessarily at the index where the search is to start.

The optional parameter endpos limits how far the string will be searched; it will be as if the string is endpos characters long, so only the characters from pos to endpos - 1 will be searched for a match. If endpos is less than pos, no match will be found; otherwise, if rx is a compiled regular expression object, rx.search(string, 0, 50) is equivalent to rx.search(string[:50], 0).

```
>>> pattern = re.compile("d")
>>> pattern.search("dog")     # Match at index 0
<re.Match object; span=(0, 1), match='d'>
>>> pattern.search("dog", 1)  # No match; search doesn't include the "d"

```

     Pattern.prefixmatch(string[, pos[, endpos] ])

If zero or more characters at the beginning of string match this regular expression, return a corresponding Match. Return None if the string does not match the pattern; note that this is different from a zero-length match.

## Regular expression objects   class re.Pattern (cont. 1)

Note that even in MULTILINE mode, this will only match at the beginning of the string and not at the beginning of each line.

The optional pos and endpos parameters have the same meaning as for the search() method.

```
>>> pattern = re.compile("o")
>>> pattern.prefixmatch("dog")     # No match as "o" is not at the start of "dog".
>>> pattern.prefixmatch("dog", 1)  # Match as "o" is the 2nd character of "dog".
<re.Match object; span=(1, 2), match='o'>

```

If you want to locate a match anywhere in string, use search() instead (see also search() vs. prefixmatch()).

This method now has two names and has long been known as match(). Use that name when you need to retain compatibility with older Python versions.

Added in version 3.15.     Pattern.match(string[, pos[, endpos] ])

[Soft deprecated](https://docs.python.org/3/glossary.html#term-soft-deprecated) since version 3.15: match() has been soft deprecated in favor of the alternate prefixmatch() name of this API which is more explicitly descriptive. Use it to better express intent. The norm in other languages and regular expression implementations is to use the term match to refer to the behavior of what Python has always called search(). See prefixmatch() vs. match().     Pattern.fullmatch(string[, pos[, endpos] ])

If the whole string matches this regular expression, return a corresponding Match. Return None if the string does not match the pattern; note that this is different from a zero-length match.

The optional pos and endpos parameters have the same meaning as for the search() method.
