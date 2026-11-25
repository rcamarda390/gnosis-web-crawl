---
title: "Strings: Matching patterns (cont. 10)"
category: general
audience: agent
tags: ["pine-script-docs"]
source_url: https://www.tradingview.com/pine-script-docs/concepts/strings
last_reviewed: 2026-11-25
verified_against: "TradingView Pine Script v6 user manual snapshot 2026-10-26"
task: "Use Strings: Matching patterns (cont. 10)."
relates_to:
  - by-subject/pine-script-docs/general/pine-script-docs-concepts-strings.md
  - by-subject/pine-script-docs/general/pine-script-docs-concepts-strings-35.md
  - by-subject/pine-script-docs/general/pine-script-docs-concepts-strings-37.md
---

# Strings

> Source: https://www.tradingview.com/pine-script-docs/concepts/strings · Verified against: TradingView Pine Script v6 user manual snapshot 2026-10-26 · Last reviewed: 2026-11-25 · Task: Use Strings: Matching patterns (cont. 10).

## Matching patterns (cont. 10)

This syntax works only for codes with leading zeros and up to four nonzero end digits. It cannot reference larger Unicode points. For example, the regex string "\\u1F5E0" matches U+1F5E (unassigned) followed by U+0030 (the 0 character), resulting in no match. It does not match U+1F5E0 (the Stock Chart character). |
|  \x{...} |  The full-range Unicode reference syntax. The hexadecimal digits enclosed in the brackets can refer to any Unicode point.

Leading zeros in the digits do not affect the matched Unicode point. For example, the regex strings "\\x{61}", "\\x{061}", "\\x{0061}", and "\\x{000061}" all match U+0061 (the a character). |

Character class and logical constructions Click to show/hide

|  Token/syntax |  Description and remarks |
|  [abc] |  A character class that matches only one of the characters listed (a, b, or c). It does not match the entire abc sequence.

Each listed character, range, or nested class between two [] brackets represents a specific possible match.

Note that several special characters have a literal meaning inside classes (e.g., the regex string "[.+$]" matches ., +, or $ literally). However, regex strings must still escape the following characters to treat them literally because they maintain a special meaning in most cases: \, [, ], ^, -. |
|  [a-z] |  A class that matches a single character in the range from a (U+0061) to z (U+007A). It is equivalent to [\x{61}-\x{7A}].

Note that the left side of the - character must have a smaller Unicode value than the right.
For example, the regex string "[f-a]" is invalid because f has the Unicode value U+0066, which is larger than the value of a.

If the dash (-) is at the start or end of the enclosed text, the regex treats it as a literal character instead of a character range marker (e.g., "[-abc]" matches -, a, b, or c literally). |
|  [a-zA-Z] |  A class containing a list of character ranges. It matches any character from a (U+0061) to z (U+007A) or A (U+0041) to Z (U+005A) only.

## Matching patterns (cont. 11)

It is equivalent to [\x{61}-\x{7A}\x{41}-\x{5A}].
The syntax [a-z[A-Z] ] also produces the same match. |
|  [^...] |  The syntax for a class that matches any character except for the ones specified.

For example, the regex string "[^abc\\n ]" matches any character except for a, b, c, \n (newline), or   (space).

Note that only a caret (^) at the start of the enclosed text signifies negation. If the character comes after that point, the regex considers it a possible literal match (e.g., "[ab^c]" matches the a, b, ^, or c character literally). |
|  [...&&[...] ] |  The syntax for a nested class structure that matches any character within the intersection of two character classes.

Example 1: The regex string "[abc&&[cde] ]" matches c exclusively because it is the only character common to both lists.

Example 2: The regex string "[a-z&&[^def] ]" matches any character from lowercase a to z except for d, e, or f. |
|  expr1|expr2 |  An OR operation that matches either the expr1 or expr2 substring. It does not include both in the match. |

Predefined classes Click to show/hide

|  Token/syntax |  Description and remarks |
|  . |  Matches any character on the line.

By default, it excludes line terminators (e.g., \n). To include line terminators in the match, add the (?s) modifier before the token in the regex string (e.g., "(?s)."). |
|  \d |  Matches a decimal digit character.

By default, it is equivalent to [0-9]. However, if the regex string includes the "(?U)" modifier before the token, it can match other Unicode characters with the “Digit” property.

For example, the string "(?U)\\d" can match characters such as U+FF11 (Fullwidth Digit One). In contrast, the only “Digit One” character matched by the [0-9] class, even with the (?U) modifier, is U+0031 (the 1 character). |
|  \D |  Matches a non-digit character.
