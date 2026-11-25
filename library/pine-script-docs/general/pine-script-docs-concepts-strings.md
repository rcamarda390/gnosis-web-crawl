---
title: "Strings"
category: general
audience: agent
tags: ["pine-script-docs"]
source_url: https://www.tradingview.com/pine-script-docs/concepts/strings
last_reviewed: 2026-11-25
verified_against: "TradingView Pine Script v6 user manual snapshot 2026-10-26"
task: "Use Strings."
relates_to:
  - by-subject/pine-script-docs/general/pine-script-docs-concepts-strings-2.md
---

# Strings

> Source: https://www.tradingview.com/pine-script-docs/concepts/strings · Verified against: TradingView Pine Script v6 user manual snapshot 2026-10-26 · Last reviewed: 2026-11-25 · Task: Use Strings.

## Introduction

Pine Script® strings are immutable values containing sequences of up to 40,960 encoded characters, such as letters, digits, symbols, spaces, control characters, or other Unicode characters and code points. Strings allow scripts to represent a wide range of data as character patterns and human-readable text.

Scripts written in Pine use strings for several purposes, such as defining titles, expressing symbol and timeframe information, setting the contexts of data requests, creating alert and debug messages, and displaying text on the chart. The specialized functions in the str namespace provide convenient ways to construct strings, create modified copies of other strings, and inspect or extract substrings.

This page explains how Pine strings work, and how to construct, inspect, and modify strings using the available str.*() functions.

NoteWe use the format “U+XXXX” throughout our documentation when referring to characters and code points in the [Unicode Standard](https://en.wikipedia.org/wiki/Unicode).

## Literal strings

Literal strings are constant “string” values whose character sequences are defined literally in the source code. In Pine Script, programmers can define literal strings using [single-line](by-subject/pine-script-docs/general/pine-script-docs-concepts-strings.md) or [multiline](by-subject/pine-script-docs/general/pine-script-docs-concepts-strings.md) syntax.

## Single-line strings

A single-line string is a literal character sequence enclosed by a single pair of ASCII quotation marks (") or apostrophes ('). All parts of the string’s definition, including the enclosing characters, occupy a single line of code.

For example, the following code snippet declares two variables that store equivalent single-line strings containing the text Hello world!:

```
//@variable A literal string containing `Hello world!`. Uses the `"` character as the enclosing delimiter.
string hello1 = "Hello world!"
//@variable A literal string containing `Hello world!`. Uses the `'` character as the enclosing delimiter.
string hello2 = 'Hello world!'
```

The " or ' enclosing delimiters in a single-line string definition are not parts of the specified character sequence. They only mark the start and end of the string in the code. These characters do not appear in outputs that display text from strings, such as [Pine Logs](by-subject/pine-script-docs/general/pine-script-docs-writing-debugging.md) or various [drawings](by-subject/pine-script-docs/general/pine-script-docs-language-type-system.md).

This example calls the [log.info()](https://www.tradingview.com/pine-script-reference/v6/#fun_log.info) function on the first bar to display the contents of the literal value "Hello world!" in the Pine Logs pane. The message in the pane displays the Hello world! text only, without the " characters:

```
//@version=6
indicator("Single-line strings demo") // The script's displayed title does not include the quotation marks.

if barstate.isfirst
    // Log `Hello world!` on the first bar. The logged text does not include `"` characters.
    log.info("Hello world!")
```
