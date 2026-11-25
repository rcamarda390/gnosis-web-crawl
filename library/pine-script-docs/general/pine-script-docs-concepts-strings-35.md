---
title: "Strings: Matching patterns (cont. 8)"
category: general
audience: agent
tags: ["pine-script-docs"]
source_url: https://www.tradingview.com/pine-script-docs/concepts/strings
last_reviewed: 2026-11-25
verified_against: "TradingView Pine Script v6 user manual snapshot 2026-10-26"
task: "Use Strings: Matching patterns (cont. 8)."
relates_to:
  - by-subject/pine-script-docs/general/pine-script-docs-concepts-strings.md
  - by-subject/pine-script-docs/general/pine-script-docs-concepts-strings-34.md
  - by-subject/pine-script-docs/general/pine-script-docs-concepts-strings-36.md
---

# Strings

> Source: https://www.tradingview.com/pine-script-docs/concepts/strings · Verified against: TradingView Pine Script v6 user manual snapshot 2026-10-26 · Last reviewed: 2026-11-25 · Task: Use Strings: Matching patterns (cont. 8).

## Matching patterns (cont. 8)

Note that:
- When creating regex strings, it is often helpful to display them in a script’s text outputs to ensure they are formatted as intended. In this script, we included a [log.info()](https://www.tradingview.com/pine-script-reference/v6/#fun_log.info) call to show the resulting regular expression and its match in the [Pine Logs](by-subject/pine-script-docs/general/pine-script-docs-writing-debugging.md) pane.
- Because the backslash (\) is an [escape character](by-subject/pine-script-docs/general/pine-script-docs-concepts-strings.md) in Pine strings, the value used as the regex argument in a [str.match()](https://www.tradingview.com/pine-script-reference/v6/#fun_str.match) call requires two consecutive backslashes for each single backslash in the regular expression.
- The \\w parts of the regex string specify the \w pattern, a predefined character class that matches word characters (letters, digits, or low lines).
- The * (asterisk) and {0,2} parts of the regular expression are quantifiers, similar to +. The asterisk requires the previous token to match zero or more times. The {0,2} quantifier requires the match to occur exactly zero to two times.
- The $ (dollar sign) character in this regular expression matches the end of the input, excluding any final line terminators (\n).
- Because the . (period) character has a special meaning in regex strings, we must prefix it with two backslashes (\\) in the string to match a literal period.

#### Regex syntax reference

Every programming language’s regex engine has unique characteristics and syntax. Some regex syntax is universal across engines, while other patterns and modifiers are engine-specific.

The tables below provide a categorized overview of the syntax patterns supported by Pine’s regex engine along with descriptions, remarks, and examples to explain how they work.

Escapes and character references Click to show/hide

|  Token/syntax |  Description and remarks |
|  \ |  Changes the meaning of the next character.

## Matching patterns (cont. 9)

Because Pine strings natively use \ as an escape character, regex strings containing it must include an additional \ to use the token in the pattern. For example, "\\" represents a single \ (escape token) in the regex, and "\\\\" represents \\ (literal backslash).

Some other characters always or conditionally represent regex syntax, including ., ^, $, *, +, ?, (, ), [, ], {, }, |, and -.
To match a special character literally, include "\\" immediately before it in the string (e.g., "\\+" matches the literal + character).

Note that some sequences of otherwise literal characters can also have syntactical meaning. See below for examples. |
|  \Q...\E |  Matches everything between \Q and \E literally, ignoring the syntactical meaning of special characters and sequences.

For example, the regex string "\\Q[^abc]\\E" matches the literal sequence of [, ^, a, b, c, and ] characters instead of creating a character class. |
|  a |  Matches the literal character a (U+0061).

By default, the regex engine is case-sensitive. If the string includes the (?i) modifier before the token, the match becomes case-insensitive. For example, the regex string "(?i)a" matches the a or A character. |
|  \t |  Matches the tab space character (U+0009). |
|  \n |  Matches the newline character (U+000A). |
|  \x61 |  A two-digit Unicode reference that matches the hexadecimal point U+0061 (the a character).

This shorthand syntax works only for codes with leading zeros and up to two nonzero end digits. It cannot reference other Unicode points. For example, the regex string "\\x2014" matches U+0020 (the space character) followed by U+0031 (the 1 character) and U+0034 (the 4 character). It does not match U+2014 (the — character). |
|  \u2014 |  A four-digit Unicode reference that matches the hexadecimal point U+2014 (—, Em Dash).
