---
title: "Strings: Matching patterns (cont. 14)"
category: general
audience: agent
tags: ["pine-script-docs"]
source_url: https://www.tradingview.com/pine-script-docs/concepts/strings
last_reviewed: 2026-11-25
verified_against: "TradingView Pine Script v6 user manual snapshot 2026-10-26"
task: "Use Strings: Matching patterns (cont. 14)."
relates_to:
  - by-subject/pine-script-docs/general/pine-script-docs-concepts-strings.md
  - by-subject/pine-script-docs/general/pine-script-docs-concepts-strings-37.md
  - by-subject/pine-script-docs/general/pine-script-docs-concepts-strings-39.md
---

# Strings

> Source: https://www.tradingview.com/pine-script-docs/concepts/strings · Verified against: TradingView Pine Script v6 user manual snapshot 2026-10-26 · Last reviewed: 2026-11-25 · Task: Use Strings: Matching patterns (cont. 14).

## Matching patterns (cont. 14)

For example, the regex string "\\p{L}" or "\\p{gc=L}" matches any Unicode point in the Letter (L) category, and "\\p{N}" matches any point in the Number (N) category.

Note that, unlike some regex engines, Pine’s regex engine does not support the long form of a category name, (e.g., "Letter" instead of "L"). |
|  \p{ClassName} |  The syntax for referencing the Unicode mapping of a [POSIX character class](https://en.wikipedia.org/wiki/Regular_expression#Character_classes), in Java notation.

For example, the regex string "\\p{XDigit}" matches a hexadecimal digit. By default, it is equivalent to "[A-Fa-f0-9]".

Note that the default behavior for POSIX classes matches only ASCII characters. To allow other Unicode matches for a POSIX class, use the (?U) modifier. For instance, "(?U)\\p{XDigit}" can match non-ASCII characters that represent hexadecimal digits, such as U+1D7D9 (the 𝟙 character). |

Group constructions Click to show/hide

|  Token/syntax |  Description and remarks |
|  (...) |  A capturing group that matches the enclosed sequence and stores the matched substring for later reference.

Each capturing group construction has an assigned group number starting from 1. The regex can reference a capturing group’s match with the \# syntax, where # represents the group number.

For example, the regex string "(a|b)cde\\1" matches a or b, followed by cde, and then another occurrence of the (a|b) group’s initial match. If the group matched a, the \1 reference also matches a. If it matched b, the reference also matches b.

If the regex does not need to use a group’s match later, using a non-capturing group is the more efficient choice, e.g., (?:...). |
|  (?<name>...) |  A named capturing group that matches the enclosed sequence and stores the matched substring with an assigned identifier.

## Matching patterns (cont. 15)

The regex can use the \k<name> syntax to reference the group’s match, where name is the assigned identifier. For example, the string "(?<myGroup>a|b)cde\\k<myGroup>" matches a or b, followed by cde, and then another instance of the substring (a or b) matched by the capturing group.

As with a standard capturing group, a named capturing group contributes to the group count and has a group number, meaning the regex can also reference a named group with the \# syntax, for example, "(?<myGroup>a|b)cde\\1". |
|  (?:...) |  A non-capturing group that matches the enclosed sequence without storing the matched substring. Unlike a capturing group, the regex string cannot reference a previous non-capturing group’s match.

For example, the regex string "(?:a|b)\\1" matches a or b, then references an unassigned group match, resulting in no match.

In contrast to all other group constructions, standard non-capturing groups can contain pattern modifiers that apply exclusively to their scopes. For example, "(?i)(?-i:a|b)c" matches a or b followed by lowercase c or uppercase C. The (?i) part of the regex activates case-insensitive matching globally, but the -i token deactivates the behavior for the group’s scope only.

Note that non-capturing groups typically have a lower computational cost than capturing groups. |
|  (?>...) |  An independent non-capturing group (atomic group). Unlike a standard non-capturing group, an atomic group consumes as many characters as possible without allowing other parts of the pattern to use them.

For example, the regex string "(?s)(?>.+).+" fails to produce a match because the atomic group (?>.+) consumes every available character, leaving nothing for the following .+ portion to match.

In contrast, the regex string "(?s)(?:.+).+" matches the entire source string because the standard non-capturing group (?:.+) releases characters from its match as needed, allowing .+ to match at least one character. |

Quantifiers Click to show/hide
