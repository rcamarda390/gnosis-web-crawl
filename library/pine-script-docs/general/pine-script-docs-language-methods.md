---
title: "Methods"
category: general
audience: agent
tags: ["pine-script-docs"]
source_url: https://www.tradingview.com/pine-script-docs/language/methods
last_reviewed: 2026-11-25
verified_against: "TradingView Pine Script v6 user manual snapshot 2026-10-26"
task: "Use Methods."
relates_to:
  - by-subject/pine-script-docs/general/pine-script-docs-language-methods-2.md
---

# Methods

> Source: https://www.tradingview.com/pine-script-docs/language/methods · Verified against: TradingView Pine Script v6 user manual snapshot 2026-10-26 · Last reviewed: 2026-11-25 · Task: Use Methods.

TipThis page contains advanced material. If you’re new to Pine Script®, start by learning about core language components – such as the [type system](by-subject/pine-script-docs/general/pine-script-docs-language-type-system.md) and [the basics](by-subject/pine-script-docs/general/pine-script-docs-language-execution-model.md) of the [execution model](by-subject/pine-script-docs/general/pine-script-docs-language-execution-model.md) – and explore other, more accessible features before venturing further.

## Introduction

Pine Script methods are specialized functions associated with values of specific [built-in types](by-subject/pine-script-docs/general/pine-script-docs-language-type-system.md), [user-defined types](by-subject/pine-script-docs/general/pine-script-docs-language-type-system.md), or [enum types](by-subject/pine-script-docs/general/pine-script-docs-language-type-system.md). They behave the same as regular functions in most regards while offering a shorter, more convenient syntax. Users can access methods using dot notation syntax on variables of the associated type, similar to accessing the fields of a Pine Script [object](by-subject/pine-script-docs/general/pine-script-docs-language-objects.md).

## Built-in methods

Pine Script features built-in methods for most [special types](by-subject/pine-script-docs/general/pine-script-docs-language-type-system.md), including [array](https://www.tradingview.com/pine-script-reference/v6/#type_array), [matrix](https://www.tradingview.com/pine-script-reference/v6/#type_matrix), [map](https://www.tradingview.com/pine-script-reference/v6/#type_map), [line](https://www.tradingview.com/pine-script-reference/v6/#type_line), [linefill](https://www.tradingview.com/pine-script-reference/v6/#type_linefill), [box](https://www.tradingview.com/pine-script-reference/v6/#type_box), [polyline](https://www.tradingview.com/pine-script-reference/v6/#type_polyline), [label](https://www.tradingview.com/pine-script-reference/v6/#type_label), [table](https://www.tradingview.com/pine-script-reference/v6/#type_table), [chart.point](https://www.tradingview.com/pine-script-reference/v6/#type_chart.point), [footprint](https://www.tradingview.com/pine-script-reference/v6/#type_footprint), and [volume_row](https://www.tradingview.com/pine-script-reference/v6/#type_volume_row). These methods provide users with a more concise way to call specialized routines for these types within their scripts.

When using these special types, the expressions:

```

<namespace>.<functionName>([paramName =] <objectName>, …)
```

and:

```

<objectName>.<functionName>(…)
```

are equivalent. For example, rather than using:

```
array.get(id, index)
```

to get the value from an array id at the specified index, we can simply use:

```
id.get(index)
```

to achieve the same effect. This notation eliminates the need for users to reference the function's namespace, as [get()](https://www.tradingview.com/pine-script-reference/v6/#fun_array.get) is a method of id in this context.

Written below is a practical example to demonstrate the usage of built-in methods in place of functions.
