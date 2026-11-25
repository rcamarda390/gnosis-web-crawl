---
title: "re — Regular expression operations: Regular expression objects   class re.Pattern (cont. 2)"
category: 3
audience: agent
tags: ["python"]
source_url: https://docs.python.org/3/library/re.html
last_reviewed: 2026-11-25
verified_against: "docs.python.org 3 3.15.2 2026-11-25"
task: "Use re — Regular expression operations: Regular expression objects   class re.Pattern (cont. 2)."
relates_to:
  - by-subject/python/3/python-3-library-re.md
  - by-subject/python/3/python-3-library-re-14.md
  - by-subject/python/3/python-3-library-re-16.md
---

# re — Regular expression operations

> Source: https://docs.python.org/3/library/re.html · Verified against: docs.python.org 3 3.15.2 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use re — Regular expression operations: Regular expression objects   class re.Pattern (cont. 2).

## Regular expression objects   class re.Pattern (cont. 2)

```
>>> pattern = re.compile("o[gh]")
>>> pattern.fullmatch("dog")      # No match as "o" is not at the start of "dog".
>>> pattern.fullmatch("ogre")     # No match as not the full string matches.
>>> pattern.fullmatch("doggie", 1, 3)   # Matches within given limits.
<re.Match object; span=(1, 3), match='og'>

```

Added in version 3.4.     Pattern.split(string, maxsplit=0)

Identical to the split() function, using the compiled pattern.    Pattern.findall(string[, pos[, endpos] ])

Similar to the findall() function, using the compiled pattern, but also accepts optional pos and endpos parameters that limit the search region like for search().    Pattern.finditer(string[, pos[, endpos] ])

Similar to the finditer() function, using the compiled pattern, but also accepts optional pos and endpos parameters that limit the search region like for search().    Pattern.sub(repl, string, count=0)

Identical to the sub() function, using the compiled pattern.    Pattern.subn(repl, string, count=0)

Identical to the subn() function, using the compiled pattern.    Pattern.flags

The regex matching flags. This is a combination of the flags given to compile(), any (?...) inline flags in the pattern, and implicit flags such as UNICODE if the pattern is a Unicode string.    Pattern.groups

The number of capturing groups in the pattern.    Pattern.groupindex

A dictionary mapping any symbolic group names defined by (?P<id>) to group numbers. The dictionary is empty if no symbolic groups were used in the pattern.    Pattern.pattern

The pattern string from which the pattern object was compiled.

Changed in version 3.7: Added support of [copy.copy()](https://docs.python.org/3/library/copy.html#copy.copy) and [copy.deepcopy()](https://docs.python.org/3/library/copy.html#copy.deepcopy). Compiled regular expression objects are considered atomic.

## Match objects

Match objects always have a boolean value of True. Since match() and search() return None when there is no match, you can test whether there was a match with a simple if statement:

```
if match := re.search(pattern, string):
    process(match)

```

    class re.Match

Match object returned by successful matches and searches.

Matches are [generic](by-subject/python/3/python-3-library-typing.md) over the type of string which was matched ([str](https://docs.python.org/3/builtins/stdtypes.html#str) or [bytes](https://docs.python.org/3/builtins/stdtypes.html#bytes)).

Changed in version 3.9: re.Match supports [] to indicate a Unicode (str) or bytes match. See [Generic Alias Type](https://docs.python.org/3/builtins/stdtypes.html#types-genericalias).     Match.expand(template)

Return the string obtained by doing backslash substitution on the template string template, as done by the sub() method. Escapes such as \n are converted to the appropriate characters, and numeric backreferences (\1, \2) and named backreferences (\g<1>, \g<name>) are replaced by the contents of the corresponding group. The backreference \g<0> will be replaced by the entire match.

Changed in version 3.5: Unmatched groups are replaced with an empty string.     Match.group([group1, ...])
