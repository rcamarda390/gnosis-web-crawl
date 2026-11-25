---
title: "Debugging: Character and pattern search (cont. 1)"
category: general
audience: agent
tags: ["pine-script-docs"]
source_url: https://www.tradingview.com/pine-script-docs/writing/debugging
last_reviewed: 2026-11-25
verified_against: "TradingView Pine Script v6 user manual snapshot 2026-10-26"
task: "Use Debugging: Character and pattern search (cont. 1)."
relates_to:
  - by-subject/pine-script-docs/general/pine-script-docs-writing-debugging.md
  - by-subject/pine-script-docs/general/pine-script-docs-writing-debugging-6.md
  - by-subject/pine-script-docs/general/pine-script-docs-writing-debugging-8.md
---

# Debugging

> Source: https://www.tradingview.com/pine-script-docs/writing/debugging · Verified against: TradingView Pine Script v6 user manual snapshot 2026-10-26 · Last reviewed: 2026-11-25 · Task: Use Debugging: Character and pattern search (cont. 1).

## Character and pattern search (cont. 1)

The “Whole word” search option activates whole-word matching. With this setting enabled, the filter includes logs containing the searched term, but only if it is separated from other text by whitespace characters or any of the following non-word characters: . (period), , (comma), : (colon), ; (semicolon), ' (apostrophe), or " (quotation mark).

For example, searching for “Confirmed” in our script’s logs with the “Whole word” setting prevents the messages containing “unconfirmed” from appearing in the results:

Note that:
- With the “Whole word” setting active, the search filter cannot match terms containing whitespaces or the other non-word characters listed above.
- Whole-word search queries can include other Unicode characters outside the ASCII range.

#### Regex

The “Regex” search option enables advanced, flexible log filtering with [regular expressions (regex)](https://en.wikipedia.org/wiki/Regular_expression). In contrast to plain text searches, which only match literal character sequences, regex searches can match variable text patterns based on the rules defined by the query’s syntax.

With regular expressions, the Pine Logs search filter can isolate logs containing various text structures, simple or complex, such as dates and times with a defined format, alphanumeric sequences with varying digits or letters, sequences of characters within specified Unicode subsets, and more.

For instance, this regex search query specifies that the displayed logs must contain “average:”, with optional trailing whitespace characters, followed by a sequence of characters representing a number greater than 0.5 and less than or equal to 1.0:

```

average:\s*(?:0\.5\d*[1-9]\d*|0\.[6-9]\d*|(?:1\.0*|1))
```

The more advanced search query below specifies that the logs must contain prefixed timestamps representing any time of day equal to or after 09:30 and before 16:00 in the chart’s time zone:

## Character and pattern search (cont. 2)

```

(?<=^\[\d{4}-\d{2}-\d{2}\x54)(?:09:3\d:[0-5]\d\.\d{3}|1[1-5]:(?:[0-5]\d[:\.]){2}\d{3})
```

For more information about regular expressions, consult the [Regex syntax reference](by-subject/pine-script-docs/general/pine-script-docs-concepts-strings.md) in this manual’s [Strings](by-subject/pine-script-docs/general/pine-script-docs-concepts-strings.md) page. Most of the described syntax works the same within the Pine Logs search filter, with a few notable differences:
- The strings used as regex arguments in [str.match()](https://www.tradingview.com/pine-script-reference/v6/#fun_str.match) calls require two consecutive backslashes (\\) for specifying escape sequences in the pattern (e.g., "\\w" means the regex matches a character from the \w class). In contrast, the Pine Logs search filter requires only a single backslash for escape sequences. Double backslashes in the search bar match the literal \ character.
- The regex search query can use the syntax \xhh or \uhhhh to reference Unicode code points in the [Basic Multilingual Plane](https://en.wikipedia.org/wiki/Plane_(Unicode)#Basic_Multilingual_Plane), where each h is a hexadecimal digit (e.g., \x67 and \u0067 refer to U+0067, the a character). However, the full-range syntax (\x{...}) is not supported.
- The search query cannot use Unicode property references, such as \p{Lu}, \p{IsGreek}, etc.
- The search query can use only the ^ and $ boundary assertions to match a logged message’s start and end boundaries. The \A, \Z, and \z assertions are not supported.
- The search query cannot use pattern modifiers globally (e.g., (?m)^abc). However, it can use some modifiers locally inside non-capturing groups (e.g., (?m:^abc)).
