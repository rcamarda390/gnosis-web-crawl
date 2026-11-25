---
title: "Maps: Maps of other collections (cont. 2)"
category: general
audience: agent
tags: ["pine-script-docs"]
source_url: https://www.tradingview.com/pine-script-docs/language/maps
last_reviewed: 2026-11-25
verified_against: "TradingView Pine Script v6 user manual snapshot 2026-10-26"
task: "Use Maps: Maps of other collections (cont. 2)."
relates_to:
  - by-subject/pine-script-docs/general/pine-script-docs-language-maps.md
  - by-subject/pine-script-docs/general/pine-script-docs-language-maps-13.md
---

# Maps

> Source: https://www.tradingview.com/pine-script-docs/language/maps · Verified against: TradingView Pine Script v6 user manual snapshot 2026-10-26 · Last reviewed: 2026-11-25 · Task: Use Maps: Maps of other collections (cont. 2).

## Maps of other collections (cont. 2)

```
//@version=6
indicator("Nested map demo")

//@variable The timeframe of the requested data.
string tf = input.timeframe("D", "Timeframe")
// Symbol inputs.
string symbol1 = input.symbol("EURUSD", "Symbol 1")
string symbol2 = input.symbol("GBPUSD", "Symbol 2")
string symbol3 = input.symbol("EURGBP", "Symbol 3")

//@type A wrapper type for maps with `string` keys and `float` values.
type Wrapper
    map<string, float> data

//@function Returns a wrapped map containing OHLCV data from the `tickerID` at the `timeframe`.
requestData(string tickerID, string timeframe) =>
    // Request a tuple of OHLCV values from the specified ticker and timeframe.
    [o, h, l, c, v] = request.security(
         tickerID, timeframe,
         [open, high, low, close, volume]
     )
    //@variable A map containing requested OHLCV data.
    result = map.new<string, float>()
    // Put key-value pairs into the `result`.
    result.put("Open", o)
    result.put("High", h)
    result.put("Low", l)
    result.put("Close", c)
    result.put("Volume", v)
    //Return the wrapped `result`.
    Wrapper.new(result)

//@function Returns a string representing `this` map of `string` keys and `Wrapper` values.
method toString(map<string, Wrapper> this) =>
    //@variable A string representation of `this` map.
    string result = "{"

    // Iterate over each `key1` and associated `wrapper` in `this`.
    for [key1, wrapper] in this
        // Add `key1` to the `result`.
        result += key1

        //@variable A string representation of the `wrapper.data` map.
        string innerStr = ": {"
        // Iterate over each `key2` and associated `value` in the wrapped map.
        for [key2, value] in wrapper.data
            // Add the key-value pair's representation to `innerStr`.
            innerStr += str.format("{0}: {1}, ", key2, str.tostring(value))

        // Replace the end of `innerStr` with "}" and add to `result`.
        result += str.replace(innerStr, ", ", "},\n", wrapper.data.size() - 1)

    // Replace the blank line at the end of `result` with "}".
    result := str.replace(result, ",\n", "}", this.size() - 1)
    result

//@variable A map of wrapped maps containing OHLCV data from multiple tickers.
var mapOfMaps = map.new<string, Wrapper>()

//@variable A label showing the contents of the `mapOfMaps`.
var debugLabel = label.new(
     bar_index, 0, color = color.navy, textcolor = color.white, size = size.huge,
     style = label.style_label_center, text_font_family = font.family_monospace
 )

// Put wrapped maps into `mapOfMaps`.
mapOfMaps.put(symbol1, requestData(symbol1, tf))
mapOfMaps.put(symbol2, requestData(symbol2, tf))
mapOfMaps.put(symbol3, requestData(symbol3, tf))

// Update the label.
debugLabel.set_text(mapOfMaps.toString())
debugLabel.set_x(bar_index)
```

## Maps of other collections (cont. 3)

[

Previous

#### Matrices](/pine-script-docs/language/matrices)

## On this page[

- Overview](#maps)[
- Introduction](#introduction)[
- Declaring a map](#declaring-a-map)[
- Using var and varip keywords](#using-var-and-varip-keywords)[
- Reading and writing](#reading-and-writing)[
- Putting and getting key-value pairs](#putting-and-getting-key-value-pairs)[
- Inspecting keys and values](#inspecting-keys-and-values)[
- map.keys() and map.values()](#mapkeys-and-mapvalues)[
- map.contains()](#mapcontains)[
- Removing key-value pairs](#removing-key-value-pairs)[
- Combining maps](#combining-maps)[
- Looping through a map](#looping-through-a-map)[
- Copying a map](#copying-a-map)[
- Shallow copies](#shallow-copies)[
- Deep copies](#deep-copies)[
- Scope and history](#scope-and-history)[
- Maps of other collections](#maps-of-other-collections)
