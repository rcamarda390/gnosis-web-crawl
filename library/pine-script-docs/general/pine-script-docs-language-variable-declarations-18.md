---
title: "Variable declarations: Variable reassignment (cont. 3)"
category: general
audience: agent
tags: ["pine-script-docs"]
source_url: https://www.tradingview.com/pine-script-docs/language/variable-declarations
last_reviewed: 2026-11-25
verified_against: "TradingView Pine Script v6 user manual snapshot 2026-10-26"
task: "Use Variable declarations: Variable reassignment (cont. 3)."
relates_to:
  - by-subject/pine-script-docs/general/pine-script-docs-language-variable-declarations.md
  - by-subject/pine-script-docs/general/pine-script-docs-language-variable-declarations-17.md
  - by-subject/pine-script-docs/general/pine-script-docs-language-variable-declarations-19.md
---

# Variable declarations

> Source: https://www.tradingview.com/pine-script-docs/language/variable-declarations · Verified against: TradingView Pine Script v6 user manual snapshot 2026-10-26 · Last reviewed: 2026-11-25 · Task: Use Variable declarations: Variable reassignment (cont. 3).

## Variable reassignment (cont. 3)

```
//@version=6
indicator("Reassigning with compound assignment operators demo", overlay = true)

//@variable Stores the length for the smoothing factor of the EMA (`alpha`).
int lengthInput = input.int(20, "Length", 1)

//@variable The EMA's smoothing factor.
float alpha = 2.0 / (lengthInput + 1.0)

//@variable Stores an initial value of 0, and is modified through reassignment.
float ema = 0.0

// Reassign the `ema` variable the previous bar's `ema` value, or the `close` value if the previous value is `na`.
// The variable no longer stores a value of 0.
ema := nz(ema[1], close)

// Multiply and reassign the `ema` variable's value.
// After this operation, the value equals the result of `nz(ema[1], close) * (1.0 - alpha)`.
ema *= (1.0 - alpha)

// Add and reassign the variable's value.
// After this operation, the value equals the result of `nz(ema[1], close) * (1.0 - alpha) + alpha * close`.
// This result on the current bar is what the `ema[1]` operation retrieves on the next bar.
ema += alpha * close

// Plot the final value of the `ema` variable for the current bar.
plot(ema, "EMA", color.blue, 3)
```

Note that:
- This script uses compound assignment operators for demonstration purposes. An equivalent way to calculate the ema value with fewer lines of code is to use a single [:=](https://www.tradingview.com/pine-script-reference/v6/#op_:=) operation to reassign the variable the result of (1.0 - alpha) * nz(ema[1], close) + alpha * close.
- Reassigning a variable can affect its [type qualifier](by-subject/pine-script-docs/general/pine-script-docs-language-type-system.md). For example, although the script initializes the ema variable using a “const” value, it also reassigns the variable using “series” expressions. Therefore, the variable inherits the “series” qualifier, because that qualifier is stronger than “const”.

## Variable reassignment (cont. 4)

Variables declared in [tuple declarations](by-subject/pine-script-docs/general/pine-script-docs-language-variable-declarations.md) are also compatible with reassignment or compound assignment operators. For example, the script below uses a tuple declaration to declare three variables that hold the result of a [ta.macd()](https://www.tradingview.com/pine-script-reference/v6/#fun_ta.macd) call, and then uses the [:=](https://www.tradingview.com/pine-script-reference/v6/#op_:=) operator on the declared macd variable to assign it a new value. It plots the value of the variable before and after the operation for comparison:

```
//@version=6
indicator("Reassigning tuple variables demo")

//@variable Stores a multiplier to apply to the histogram value while modifying the `macd` variable.
float factorInput = input.float(2.0, "Factor")

// Declare three variables to store the MACD, signal, and histogram values from `ta.macd()`.
[macd, sig, hist] = ta.macd(close, 12, 26, 9)

// Plot the initial value of the `macd` variable. The reassignment operation below does not affect this plot.
plot(macd, "Initial `macd` value", color.blue, 2)

// Reassign the `macd` variable a new value.
macd := sig + hist * factorInput

// Plot the new value of the `macd` variable.
plot(macd, "Modified `macd` value", color.orange, 2)
```

Note that:
- A reassignment or compound assignment operation does not apply to a variable in any code before that operation in the script. The two [plot()](https://www.tradingview.com/pine-script-reference/v6/#fun_plot) calls demonstrate this behavior. Although both calls use the macd variable, they show different results because the first call uses the variable’s initial value, and the second uses the variable’s value after executing the [:=](https://www.tradingview.com/pine-script-reference/v6/#op_:=) operation.
