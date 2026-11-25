---
title: "Strings: Matching patterns (cont. 16)"
category: general
audience: agent
tags: ["pine-script-docs"]
source_url: https://www.tradingview.com/pine-script-docs/concepts/strings
last_reviewed: 2026-11-25
verified_against: "TradingView Pine Script v6 user manual snapshot 2026-10-26"
task: "Use Strings: Matching patterns (cont. 16)."
relates_to:
  - by-subject/pine-script-docs/general/pine-script-docs-concepts-strings.md
  - by-subject/pine-script-docs/general/pine-script-docs-concepts-strings-38.md
  - by-subject/pine-script-docs/general/pine-script-docs-concepts-strings-40.md
---

# Strings

> Source: https://www.tradingview.com/pine-script-docs/concepts/strings · Verified against: TradingView Pine Script v6 user manual snapshot 2026-10-26 · Last reviewed: 2026-11-25 · Task: Use Strings: Matching patterns (cont. 16).

## Matching patterns (cont. 16)

|  Token/syntax |  Description and remarks |
|  ? |  Appending ? to a character, group, or class specifies that the matched substring must contain the pattern once or not at all.

For example, the regex string "a?bc?" matches abc, ab, bc, or b because a and c are optional.

By default, regex quantifiers are greedy, meaning they match as many characters as possible, releasing some as necessary. Adding ? to another quantifier makes it lazy, meaning it matches the fewest characters possible, expanding its match only when required.

For example, with a source string of "a12b34b", the regex string "a.*b" matches the entire sequence, whereas "a.*?b" matches the smallest valid substring with the pattern, which is a12b. |
|  * |  Appending * to a character, group, or class specifies that the matched substring must contain the pattern zero or more times consecutively.

For example, the regex string "a*b" matches zero or more consecutive a characters followed by a single b character. |
|  + |  Appending + to a character, group, or class specifies that the matched substring must contain the pattern one or more times consecutively.

For example, the regex string "\\w+abc" matches one or more consecutive word characters followed by abc.

Adding + to another quantifier makes it possessive. Unlike a greedy quantifier (default), which releases characters from the match as necessary, a possessive quantifier consumes as many characters as possible without releasing them for use in other parts of the pattern.

For instance, the regex string "\\w++abc" fails to produce a match because \w++ consumes all word characters in the pattern, including a, b, and c, leaving none for the abc portion to match. |
|  {n} |  Appending {n} to a character, group, or class specifies that the matched substring must contain the pattern exactly n times consecutively, where n >= 0.

## Matching patterns (cont. 17)

For example, the regex string "[abc]{2}" matches two consecutive characters from the [abc] class, meaning the possible substrings are aa, ab, ac, ba, bb, bc, ca, cb, or cc. |
|  {n,} |  Appending {n,} to a character, group, or class specifies that the matched substring must contain the pattern at least n times consecutively, where n >= 0.

For example, the regex string "a{1,}b{2,}" matches one or more consecutive a characters followed by two or more consecutive b characters. |
|  {n, m} |  Appending {n, m} to a character, group, or class specifies that the matched substring must contain the pattern at least n times but no more than m times, where n >= 0, m >= 0, and m >= n.

For example, the regex string "\\w{1,5}b{2,4}" matches one to five consecutive word characters followed by two to four repeated b characters. |

Boundary assertions Click to show/hide

|  Token/syntax |  Description and remarks |
|  \A |  Matches the starting point of the source string without consuming characters. It enables the regex to isolate the initial pattern in a string without allowing matches in other locations.

For example, the regex string "\\A\\w+" matches a sequence of one or more word characters only if the sequence is at the start of the source string. |
|  ^ |  When this character is outside a character class construction (i.e., [^...]), it matches the starting point of a line in the source string without consuming characters.

By default, the character performs the same match as \A. However, if the regex string uses the (?m) modifier, it can also match a point immediately after a newline character (\n).
