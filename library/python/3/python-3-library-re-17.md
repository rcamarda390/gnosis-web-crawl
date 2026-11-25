---
title: "re — Regular expression operations: Match objects (cont. 3)"
category: 3
audience: agent
tags: ["python"]
source_url: https://docs.python.org/3/library/re.html
last_reviewed: 2026-11-25
verified_against: "docs.python.org 3 3.15.2 2026-11-25"
task: "Use re — Regular expression operations: Match objects (cont. 3)."
relates_to:
  - by-subject/python/3/python-3-library-re.md
  - by-subject/python/3/python-3-library-re-16.md
  - by-subject/python/3/python-3-library-re-18.md
---

# re — Regular expression operations

> Source: https://docs.python.org/3/library/re.html · Verified against: docs.python.org 3 3.15.2 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use re — Regular expression operations: Match objects (cont. 3).

## Match objects (cont. 3)

Return the indices of the start and end of the substring matched by group; group defaults to zero (meaning the whole matched substring). Return -1 if group exists but did not contribute to the match. For a match object m, and a group g that did contribute to the match, the substring matched by group g (equivalent to m.group(g)) is

```
m.string[m.start(g):m.end(g)]

```

Note that m.start(group) will equal m.end(group) if group matched a null string. For example, after m = re.search('b(c?)', 'cba'), m.start(0) is 1, m.end(0) is 2, m.start(1) and m.end(1) are both 2, and m.start(2) raises an [IndexError](https://docs.python.org/3/builtins/exceptions.html#IndexError) exception.

An example that will remove remove_this from email addresses:

```
>>> email = "tony@tiremove_thisger.net"
>>> m = re.search("remove_this", email)
>>> email[:m.start()] + email[m.end():]
'tony@tiger.net'

```

     Match.span([group])

For a match m, return the 2-tuple (m.start(group), m.end(group)). Note that if group did not contribute to the match, this is (-1, -1). group defaults to zero, the entire match.    Match.pos

The value of pos which was passed to the search() or match() method of a regex object. This is the index into the string at which the RE engine started looking for a match.    Match.endpos

The value of endpos which was passed to the search() or match() method of a regex object. This is the index into the string beyond which the RE engine will not go.    Match.lastindex

The integer index of the last matched capturing group, or None if no group was matched at all. For example, the expressions (a)b, ((a)(b)), and ((ab)) will have lastindex == 1 if applied to the string 'ab', while the expression (a)(b) will have lastindex == 2, if applied to the same string.    Match.lastgroup

## Match objects (cont. 4)

The name of the last matched capturing group, or None if the group didn’t have a name, or if no group was matched at all.    Match.re

The regular expression object whose match() or search() method produced this match instance.    Match.string

The string passed to match() or search().

Changed in version 3.7: Added support of [copy.copy()](https://docs.python.org/3/library/copy.html#copy.copy) and [copy.deepcopy()](https://docs.python.org/3/library/copy.html#copy.deepcopy). Match objects are considered atomic.

## Checking for a pair

In this example, we’ll use the following helper function to display match objects a little more gracefully:

```
def displaymatch(match):
    if match is None:
        return None
    return '<Match: %r, groups=%r>' % (match.group(), match.groups())

```

Suppose you are writing a poker program where a player’s hand is represented as a 5-character string with each character representing a card, “a” for ace, “k” for king, “q” for queen, “j” for jack, “t” for 10, and “2” through “9” representing the card with that value.

To see if a given string is a valid hand, one could do the following:

```
>>> valid_hand_re = re.compile(r"^[a2-9tjqk]{5}$")
>>> displaymatch(valid_hand_re.search("akt5q"))  # Valid.
"<Match: 'akt5q', groups=()>"
>>> displaymatch(valid_hand_re.search("akt5e"))  # Invalid.
>>> displaymatch(valid_hand_re.search("akt"))    # Invalid.
>>> displaymatch(valid_hand_re.search("727ak"))  # Valid.
"<Match: '727ak', groups=()>"

```

That last hand, "727ak", contained a pair, or two of the same valued cards. To match this with a regular expression, one could use backreferences as such:

```
>>> pair_re = re.compile(r".*(.).*\1")
>>> displaymatch(pair_re.prefixmatch("717ak"))     # Pair of 7s.
"<Match: '717', groups=('7',)>"
>>> displaymatch(pair_re.prefixmatch("718ak"))     # No pairs.
>>> displaymatch(pair_re.prefixmatch("354aa"))     # Pair of aces.
"<Match: '354aa', groups=('a',)>"

```

To find out what card the pair consists of, one could use the group() method of the match object in the following manner:
