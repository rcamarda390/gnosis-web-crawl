---
title: "Enums: Shadowing"
category: general
audience: agent
tags: ["pine-script-docs"]
source_url: https://www.tradingview.com/pine-script-docs/language/enums
last_reviewed: 2026-11-25
verified_against: "TradingView Pine Script v6 user manual snapshot 2026-10-26"
task: "Use Enums: Shadowing."
relates_to:
  - by-subject/pine-script-docs/general/pine-script-docs-language-enums.md
  - by-subject/pine-script-docs/general/pine-script-docs-language-enums-6.md
---

# Enums

> Source: https://www.tradingview.com/pine-script-docs/language/enums · Verified against: TradingView Pine Script v6 user manual snapshot 2026-10-26 · Last reviewed: 2026-11-25 · Task: Use Enums: Shadowing.

## Shadowing

In contrast to [user-defined types (UDTs)](by-subject/pine-script-docs/general/pine-script-docs-language-type-system.md), which can have names that shadow some built-in types or namespaces, enum types require unique names that do not match any built-in types or namespaces.

For example, this code declares four enums named Syminfo, syminfo, polyline, and ta. The last three all cause a compilation error because their names match built-in namespaces:

```
//@version=6
indicator("Shadowing demo")

// Naming an enum "Syminfo" with a capital "S" works without an issue.
enum Syminfo
    abcd

// In contrast, the names "syminfo", "polyline", "ta", etc. cause a compilation error because they match
// built-in namespaces:
enum syminfo
    abcd

enum polyline
    abcd

enum ta
    abcd
```

 [

Previous

####   Objects  ](/pine-script-docs/language/objects) [

Next

####  Methods   ](/pine-script-docs/language/methods)

## On this page[

- Overview](#enums)[
- Introduction](#introduction)[
- Declaring an enum](#declaring-an-enum)[
- Using enums](#using-enums)[
- Utilizing field titles](#utilizing-field-titles)[
- Collecting enum members](#collecting-enum-members)[
- Shadowing](#shadowing)
