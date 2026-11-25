---
title: "Strings: Matching patterns (cont. 12)"
category: general
audience: agent
tags: ["pine-script-docs"]
source_url: https://www.tradingview.com/pine-script-docs/concepts/strings
last_reviewed: 2026-11-25
verified_against: "TradingView Pine Script v6 user manual snapshot 2026-10-26"
task: "Use Strings: Matching patterns (cont. 12)."
relates_to:
  - by-subject/pine-script-docs/general/pine-script-docs-concepts-strings.md
  - by-subject/pine-script-docs/general/pine-script-docs-concepts-strings-36.md
  - by-subject/pine-script-docs/general/pine-script-docs-concepts-strings-38.md
---

# Strings

> Source: https://www.tradingview.com/pine-script-docs/concepts/strings · Verified against: TradingView Pine Script v6 user manual snapshot 2026-10-26 · Last reviewed: 2026-11-25 · Task: Use Strings: Matching patterns (cont. 12).

## Matching patterns (cont. 12)

By default, it is equivalent to [^0-9], which does not negate other Unicode digits. To exclude other Unicode digits from the match, include the (?U) modifier before the token in the regex string (e.g., "(?U)\\D"). |
|  \w |  Matches a word character (letter, digit, or low line).

By default, it is equivalent to [a-zA-Z0-9_], which excludes other Unicode characters. To include other Unicode letters, digits, or low lines in the match, add the (?U) modifier before the token in the regex string.
For example, "(?U)\\w" can match characters such as U+FE4F (Wavy Low Line), whereas the only low line character the [a-zA-Z0-9_] class matches is U+005F (_). |
|  \W |  Matches a non-word character.

By default, it is equivalent to [^a-zA-Z0-9_], which does not negate other Unicode characters. To exclude other Unicode word characters from the match, include the (?U) modifier before the token (e.g., "(?U)\\W"). |
|  \h |  Matches a horizontal whitespace character, such as the tab space (\t), standard space, and other characters such as U+2003 (Em Space).

The token matches other Unicode characters, even if the regex string includes the (?-U) modifier. |
|  \H |  Matches a character that is not a horizontal whitespace. It also excludes other Unicode spaces, even if the regex string includes the (?-U) modifier |
|  \s |  Matches a whitespace or other control character. In contrast to \h, this token covers a broader range of characters, including vertical spaces such as \n. |
|  \S |  Matches a non-whitespace character. In contrast to \H, this token excludes a broader character range of characters from the match. |

Unicode property classes Click to show/hide

## Matching patterns (cont. 13)

|  Token/syntax |  Description and remarks |
|  \p{...} |  The syntax to match a Unicode point that has a specific [property](https://en.wikipedia.org/wiki/Unicode_character_property), such as [script type](https://en.wikipedia.org/wiki/Script_(Unicode)), [block](https://en.wikipedia.org/wiki/Unicode_block), [general category](https://en.wikipedia.org/wiki/Unicode_character_property#General_Category), etc. See the following rows to learn the required syntax for different common Unicode property references.

To match any character that does not have a specific Unicode property, use the uppercase P in the syntax (\P{...}) |
|  \p{IsScriptName} or
\p{Script=ScriptName} |  [Unicode script](https://en.wikipedia.org/wiki/Script_(Unicode)#List_of_encoded_scripts) reference syntax. Matches any code point belonging to the ScriptName Unicode script. The specified name must not contain spaces.

For example, the regex strings "\\p{IsLatin}" and "\\p{Script=Latin}" both match any Unicode point that is part of the [Latin script](https://en.wikipedia.org/wiki/Latin_script_in_Unicode). |
|  \p{InBlockName} or
\p{Block=BlockName} |  [Unicode block](https://en.wikipedia.org/wiki/Unicode_block#List_of_blocks) reference syntax. Matches any code point belonging to the BlockName Unicode block. The specified name must not contain spaces.

For example, the regex string "\\p{InBasicLatin}" matches any Unicode point that is part of the [Basic Latin](https://en.wikipedia.org/wiki/Basic_Latin_(Unicode_block)) block, and "\\p{Block=Latin-1Supplement}" matches any point belonging to the [Latin-1 Supplement](https://en.wikipedia.org/wiki/Latin-1_Supplement) block. |
|  \p{category} or
\p{gc=category} |  Unicode [general category](https://en.wikipedia.org/wiki/Unicode_character_property#General_Category) reference syntax. Matches any Unicode point with the assigned category abbreviation.
