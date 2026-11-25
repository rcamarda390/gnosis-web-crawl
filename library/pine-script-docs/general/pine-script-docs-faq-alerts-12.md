---
title: "Alerts: How can I create JSON messages in my alerts?"
category: general
audience: agent
tags: ["pine-script-docs"]
source_url: https://www.tradingview.com/pine-script-docs/faq/alerts
last_reviewed: 2026-11-25
verified_against: "TradingView Pine Script v6 user manual snapshot 2026-10-26"
task: "Use Alerts: How can I create JSON messages in my alerts?."
relates_to:
  - by-subject/pine-script-docs/general/pine-script-docs-faq-alerts.md
  - by-subject/pine-script-docs/general/pine-script-docs-faq-alerts-11.md
  - by-subject/pine-script-docs/general/pine-script-docs-faq-alerts-13.md
---

# Alerts

> Source: https://www.tradingview.com/pine-script-docs/faq/alerts · Verified against: TradingView Pine Script v6 user manual snapshot 2026-10-26 · Last reviewed: 2026-11-25 · Task: Use Alerts: How can I create JSON messages in my alerts?.

## How can I create JSON messages in my alerts?

Alerts can send messages containing JavaScript Object Notation (JSON) to [webhooks](https://www.tradingview.com/support/solutions/43000529348-about-webhooks/). Pine Script does not include any built-in functions to produce JSON, but programmers can create JSON messages in Pine by constructing “string” representations.

When constructing JSON representations, ensure the keys and values intended as strings in the JSON-formatted text use double quotes, not single quotes.

The following example shows three ways to construct JSON strings in Pine Script:
1.

Static JSON Strings

Define separate alerts with predefined JSON-formatted strings. This method is the simplest.
1.

Placeholders

Use [placeholders](by-subject/pine-script-docs/general/pine-script-docs-concepts-alerts.md) in the alert message, such as {{close}} and {{volume}}, to add dynamic values to the JSON. The alert instance replaces the placeholders with corresponding values when it fires. This method can create richer alerts, especially for [strategies](by-subject/pine-script-docs/general/pine-script-docs-concepts-strategies.md), which have [extra placeholders](https://www.tradingview.com/support/solutions/43000481368-strategy-alerts/) for their calculated values. See [this section](by-subject/pine-script-docs/general/pine-script-docs-faq-alerts.md) above for an example.
1.

Dynamic strings

Use the functions in the str.*() namespace and “string” concatenation to create dynamic JSON-formatted text. This method is the most customizable and advanced. Our script below shows a simple, straightforward example of this approach. When using dynamic string formatting to construct JSON strings, ensure the resulting JSON is valid for all the combined values.

## How can I create JSON messages in my alerts? (cont. 1)

```
//@version=6
indicator("JSON example", overlay = true)

// Define EMA cross conditions to trigger alerts, and plot the ema on the chart.
float ema = ta.ema(close, 21)
bool crossUp    = ta.crossover(close, ema)
bool crossDown  = ta.crossunder(close, ema)
plot(ta.ema(close, 21))

// ————— Method 1 - Separate alerts with static messages.
string alertMessage1a = '{"method": 1, "action": "buy", "direction": "long", "text": "Price crossed above EMA"}'
string alertMessage1b = '{"method": 1, "action": "sell", "direction": "short", "text": "Price crossed below EMA"}'
alertcondition(crossUp,     "Method 1 - Cross up",   alertMessage1a)
alertcondition(crossDown,   "Method 1 - Cross down", alertMessage1b)

// Rendered alert:
// {
//     "method": 1,
//     "action": "buy",
//     "direction": "long",
//     "text": "Price crossed above EMA"
// }

// ————— Method 2 - Using placeholders for dynamic values.
string alertMessage2 = '{"method": 2, "price": {{close}}, "volume": {{volume}}, "ema": {{plot_0}}}'
alertcondition(crossUp, "Method 2 - Cross Up", alertMessage2)

// Rendered alert:
// {
//     "method": 2,
//     "price": 2066.29,
//     "volume": 100.859,
//     "ema": 2066.286
// }

// ————— Method 3 - String concatenation using dynamic values.
string alertMessage3 =
 '{"method": 3, "price": ' + str.tostring(close) + ', "volume": ' + str.tostring(volume) + ', "ema": ' + str.tostring(ema) + '}'
if crossUp
    alert(alertMessage3, alert.freq_once_per_bar_close)

// Rendered alert:
// {
//     "method": 3,
//     "price": 2052.27,
//     "volume": 107.683,
//     "ema": 2052.168
// }
```

## How can I create JSON messages in my alerts? (cont. 2)

Before using the JSON-formatted string in alerts for real-world applications, such as sending messages to place orders, test and validate the JSON message to ensure it works as intended:
- Send alerts to an email address to see how the JSON message appears.
- Copy the alert message from the email into an online JSON validation tool.
- Use an API client application to check the server response to the request.

Refer to [this Wikipedia page](https://en.wikipedia.org/wiki/JSON) to learn more about JSON format. To learn more about how alerts send information using webhooks, see the Help Center article on [webhooks](https://www.tradingview.com/support/solutions/43000529348-about-webhooks/).
