---
title: "Strings: Matching patterns (cont. 18)"
category: general
audience: agent
tags: ["pine-script-docs"]
source_url: https://www.tradingview.com/pine-script-docs/concepts/strings
last_reviewed: 2026-11-25
verified_against: "TradingView Pine Script v6 user manual snapshot 2026-10-26"
task: "Use Strings: Matching patterns (cont. 18)."
relates_to:
  - by-subject/pine-script-docs/general/pine-script-docs-concepts-strings.md
  - by-subject/pine-script-docs/general/pine-script-docs-concepts-strings-39.md
  - by-subject/pine-script-docs/general/pine-script-docs-concepts-strings-41.md
---

# Strings

> Source: https://www.tradingview.com/pine-script-docs/concepts/strings · Verified against: TradingView Pine Script v6 user manual snapshot 2026-10-26 · Last reviewed: 2026-11-25 · Task: Use Strings: Matching patterns (cont. 18).

## Matching patterns (cont. 18)

For example, the regex string "(?m)^[xyz]" matches x, y, or z if the character is at the start of the source string or immediately after the \n character. |
|  \Z |  Matches the ending point of the source string, or the point immediately before the final character if it is \n, without consuming characters. It enables the regex to isolate the final pattern in a string without allowing matches in other locations.

For example, the regex string "\\w+\\Z" matches a sequence of one or more word characters only if the sequence is at the end of the source string or immediately before the final line terminator. |
|  \z |  Matches the absolute ending point of the source string without consuming characters. Unlike \Z (uppercase), this token does not match the point before any final line terminator.

For example, the regex string "(?s)\\w+.*\\z" matches a sequence of one or more word characters, followed by zero or more extra characters, only if the sequence is at the absolute end of the source string. |
|  $ |  Matches the ending point of a line in the source string without consuming characters.

By default, it performs the same match as \Z (uppercase). However, if the regex string uses the (?m) modifier, it can match any point immediately before a newline (\n) character. For example, the regex string "(?m)[123]$" matches 1, 2, or 3 only if the character is at the end of the source string or immediately before the \n character. |
|  \b |  Matches a word boundary, which is the point immediately before or after a sequence of word characters (members of the \w class).

For example, the regex string "\\babc" matches abc only if it is at the starting point of a word character sequence. |
|  \B |  Matches a non-word boundary, which is any point between characters that is not the start or end of a word character sequence.

For example, the regex string "\\Babc" matches abc only if it is not at the start of a word character sequence. |

## Matching patterns (cont. 19)

Lookahead and lookbehind assertions Click to show/hide

|  Token/syntax |  Description and remarks |
|  (?=...) |  A positive lookahead assertion that checks whether the specified sequence immediately follows the current match location, without consuming characters.

For example, the regex string "a(?=b)" matches the a character only if b occurs immediately after that point, and it does not include b in the matched substring. |
|  (?!...) |  A negative lookahead assertion that checks whether the specified sequence does not immediately follow the current match location, without consuming characters.

For example, the regex string "a(?!b)" matches the a character only if the b character does not immediately follow it. |
|  (?<=...) |  A positive lookbehind assertion that checks whether the specified sequence immediately precedes the current match location, without consuming characters.

For example, the regex string "(?<=a)b" matches the b character only if the a character occurs immediately before that point, and it does not include a in the matched substring. |
|  (?<!...) |  A negative lookbehind assertion that checks whether the specified sequence does not immediately precede the current match location, without consuming characters.

For example, the regex string "(?<!a)b" matches the b character only if the a character does not immediately precede it. |

Pattern modifiers Click to show/hide

|  Token/syntax |  Description and remarks |
|  (?...) |  This syntax applies a global list of inline pattern modifiers (flags) to the regex string. Pattern modifiers change the matching behaviors of the regex engine. All parts of the regex string that come after this syntax update their behaviors based on the specified modifiers, and those behaviors persist from that point until explicitly overridden.

For example, "(?mi)" activates multiline and case-insensitive modes for the rest of the regex string.
