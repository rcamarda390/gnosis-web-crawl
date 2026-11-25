---
title: "re — Regular expression operations: Special sequences (cont. 1)"
category: 3
audience: agent
tags: ["python"]
source_url: https://docs.python.org/3/library/re.html
last_reviewed: 2026-11-25
verified_against: "docs.python.org 3 3.15.2 2026-11-25"
task: "Use re — Regular expression operations: Special sequences (cont. 1)."
relates_to:
  - by-subject/python/3/python-3-library-re.md
  - by-subject/python/3/python-3-library-re-6.md
  - by-subject/python/3/python-3-library-re-8.md
---

# re — Regular expression operations

> Source: https://docs.python.org/3/library/re.html · Verified against: docs.python.org 3 3.15.2 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use re — Regular expression operations: Special sequences (cont. 1).

## Special sequences (cont. 1)

Matches the empty string, but only when it is not at the beginning or end of a word. This means that r'at\B' matches 'athens', 'atom', 'attorney', but not 'at', 'at.', or 'at!'. \B is the opposite of \b, so word characters in Unicode (str) patterns are Unicode alphanumerics or the underscore, although this can be changed by using the ASCII flag. Word boundaries are determined by the current locale if the LOCALE flag is used.

Changed in version 3.14: \B now matches empty input string.

#### \d  For Unicode (str) patterns:

Matches any Unicode decimal digit (that is, any character in Unicode character category [ [Nd] ](https://www.unicode.org/versions/Unicode15.0.0/ch04.pdf#G134153)). This includes [0-9], and also many other digit characters.

Matches [0-9] if the ASCII flag is used.  For 8-bit (bytes) patterns:

Matches any decimal digit in the ASCII character set; this is equivalent to [0-9].

#### \D

Matches any character which is not a decimal digit. This is the opposite of \d.

Matches [^0-9] if the ASCII flag is used.

#### \s  For Unicode (str) patterns:

Matches Unicode whitespace characters (as defined by [str.isspace()](https://docs.python.org/3/builtins/stdtypes.html#str.isspace)). This includes [ \t\n\r\f\v], and also many other characters, for example the non-breaking spaces mandated by typography rules in many languages.

Matches [ \t\n\r\f\v] if the ASCII flag is used.  For 8-bit (bytes) patterns:

Matches characters considered whitespace in the ASCII character set; this is equivalent to [ \t\n\r\f\v].

#### \S

Matches any character which is not a whitespace character. This is the opposite of \s.

Matches [^ \t\n\r\f\v] if the ASCII flag is used.

#### \w  For Unicode (str) patterns:

Matches Unicode word characters; this includes all Unicode alphanumeric characters (as defined by [str.isalnum()](https://docs.python.org/3/builtins/stdtypes.html#str.isalnum)), as well as the underscore (_).

## Special sequences (cont. 2)

Matches [a-zA-Z0-9_] if the ASCII flag is used.  For 8-bit (bytes) patterns:

Matches characters considered alphanumeric in the ASCII character set; this is equivalent to [a-zA-Z0-9_]. If the LOCALE flag is used, matches characters considered alphanumeric in the current locale and the underscore.

#### \W

Matches any character which is not a word character. This is the opposite of \w. By default, matches non-underscore (_) characters for which [str.isalnum()](https://docs.python.org/3/builtins/stdtypes.html#str.isalnum) returns False.

Matches [^a-zA-Z0-9_] if the ASCII flag is used.

If the LOCALE flag is used, matches characters which are neither alphanumeric in the current locale nor the underscore.

#### \z

Matches only at the end of the string.

Added in version 3.14.

#### \Z

The same as \z. For compatibility with old Python versions.

## Standard escapes

Most of the [escape sequences](https://docs.python.org/3/reference/lexical_analysis.html#escape-sequences) supported by Python string literals are also accepted by the regular expression parser:

```
\a      \b      \f      \n
\N      \r      \t      \u
\U      \v      \x      \\

```

(Note that \b is used to represent word boundaries, and means “backspace” only inside character classes.)

'\u', '\U', and '\N' escape sequences are only recognized in Unicode (str) patterns. In bytes patterns they are errors. Unknown escapes of ASCII letters are reserved for future use and treated as errors.

Octal escapes are included in a limited form. If the first digit is a 0, or if there are three octal digits, it is considered an octal escape. Otherwise, it is a group reference. As for string literals, octal escapes are always at most three digits in length.

Changed in version 3.3: The '\u' and '\U' escape sequences have been added.

Changed in version 3.6: Unknown escapes consisting of '\' and an ASCII letter now are errors.

Changed in version 3.8: The '\N{name}' escape sequence has been added. As in string literals, it expands to the named Unicode character (e.g. '\N{EM DASH}').
