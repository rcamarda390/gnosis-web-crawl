---
title: "Strings: Matching patterns (cont. 20)"
category: general
audience: agent
tags: ["pine-script-docs"]
source_url: https://www.tradingview.com/pine-script-docs/concepts/strings
last_reviewed: 2026-11-25
verified_against: "TradingView Pine Script v6 user manual snapshot 2026-10-26"
task: "Use Strings: Matching patterns (cont. 20)."
relates_to:
  - by-subject/pine-script-docs/general/pine-script-docs-concepts-strings.md
  - by-subject/pine-script-docs/general/pine-script-docs-concepts-strings-40.md
  - by-subject/pine-script-docs/general/pine-script-docs-concepts-strings-42.md
---

# Strings

> Source: https://www.tradingview.com/pine-script-docs/concepts/strings · Verified against: TradingView Pine Script v6 user manual snapshot 2026-10-26 · Last reviewed: 2026-11-25 · Task: Use Strings: Matching patterns (cont. 20).

## Matching patterns (cont. 20)

To deactivate modifiers, include the - character before the list of modifier tokens. For instance, "(?-mi)" deactivates multiline and case-insensitive modes for the rest of the regex string.

Standard non-capturing groups can also utilize modifiers locally, allowing different behaviors exclusively within group constructions.

For example, "(?U:\\d)123" activates Unicode-aware matching only for the specific group. The modifier does not apply globally, meaning the remaining 123 part of the regex string can only match ASCII characters.

See the rows below for details about the most common, useful pattern modifiers for Pine regex strings. |
|  i |  The i character represents case-insensitive mode when used as a global modifier ((?i)) or group modifier ((?i:...)).

For example, the regex string "a(?i)b(?-i)c" matches lowercase a, uppercase B or lowercase b, and then lowercase c.

Note that case-insensitive mode only applies to ASCII characters unless Unicode-aware mode is active. |
|  m |  The m character represents multiline mode when used as a global modifier ((?m)) or group modifier ((?m:...)).

By default, the ^ and $ boundary assertions match the start and end of the source string, excluding final line terminators. With multiline mode enabled, they match the start and end boundaries of any separate line in the string.

For example, the regex string "^abc" matches abc only if the source string starts with that sequence, whereas "(?m)^abc" matches abc if it is at the start of the string or immediately follows a newline character (\n). |
|  s |  The lowercase s character represents single-line mode (dotall mode) when used as a global modifier ((?s)) or group modifier ((?s:...)).

By default, the . character matches any character except for line terminators such as \n. With single-line mode enabled, the regex treats the source string as one line, allowing the character to match line terminators.

## Matching patterns (cont. 21)

For example, using the regex string ".+" on the source string "ab\nc" matches ab only, whereas "(?m).+" matches the entire source string. |
|  U |  The uppercase U character represents Unicode-aware mode when used as a global modifier ((?U)) or group modifier ((?U:...)).

By default, most of the regex engine’s predefined character classes and mapped POSIX classes do not match non-ASCII characters. With Unicode-aware mode enabled, the regex allows these classes, and various ASCII character tokens, to match related Unicode characters.

For example, the regex string "\\d(?U)\\d+" matches a single ASCII digit followed by one or more Unicode digit characters. |
|  x |  The lowercase x character represents verbose mode (comments mode) when used as a global modifier ((?x)) or group modifier ((?x:...)).

In this mode, the regex string ignores whitespace characters and treats sequences starting with # as comments.

For example, the regex string "(?x)[a-f ] 1 2\n3 # this is a comment!" produces the same match as "[a-f]123". It does not match the space or newline characters, or anything starting from the # character.

 Regex strings with this modifier can include multiple comments on separate lines (e.g., "a #match 'a' \nb #followed by 'b'" matches ab).

To match whitespaces or the # character in this mode, escape them using backslashes or the \Q...\E syntax. For instance, "(?x)\\#\\ \\# #comment" and "(?x)\\Q# #\\E #comment" both literally match the sequence # #. |

[

Previous

#### Strategies](/pine-script-docs/concepts/strategies)[

Next

#### Time](/pine-script-docs/concepts/time)
