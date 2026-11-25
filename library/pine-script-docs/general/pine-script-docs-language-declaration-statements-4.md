---
title: "Declaration statements: ​overlay​, ​scale​, and ​behind_chart​"
category: general
audience: agent
tags: ["pine-script-docs"]
source_url: https://www.tradingview.com/pine-script-docs/language/declaration-statements
last_reviewed: 2026-11-25
verified_against: "TradingView Pine Script v6 user manual snapshot 2026-10-26"
task: "Use Declaration statements: ​overlay​, ​scale​, and ​behind_chart​."
relates_to:
  - by-subject/pine-script-docs/general/pine-script-docs-language-declaration-statements.md
  - by-subject/pine-script-docs/general/pine-script-docs-language-declaration-statements-3.md
  - by-subject/pine-script-docs/general/pine-script-docs-language-declaration-statements-5.md
---

# Declaration statements

> Source: https://www.tradingview.com/pine-script-docs/language/declaration-statements · Verified against: TradingView Pine Script v6 user manual snapshot 2026-10-26 · Last reviewed: 2026-11-25 · Task: Use Declaration statements: ​overlay​, ​scale​, and ​behind_chart​.

## ​overlay​, ​scale​, and ​behind_chart​

The overlay, scale, and behind_chart parameters of the declaration statement configure where the script displays its chart outputs. They control the global default display location and scaling behavior of the script’s [visuals](by-subject/pine-script-docs/general/pine-script-docs-visuals-overview.md), separate to the individual properties of [plot visuals](by-subject/pine-script-docs/general/pine-script-docs-visuals-overview.md) or [drawing visuals](by-subject/pine-script-docs/general/pine-script-docs-visuals-overview.md).

NoteThese parameters affect a script’s visuals only once, when the user first adds the script to their chart. If an instance of the script is already on the chart, changing the overlay, scale, or behind_chart arguments in the declaration statement does not affect that instance’s display location or scale. Programmers must re-add the script to the chart to view the results of such changes.

The overlay parameter specifies which default chart pane the script uses to display its visuals when the user adds the script to their chart. If the argument is true, the script’s visuals appear in the main chart pane by default, or in another script’s pane if the user adds it to the chart via the “Add indicator/strategy on” option in the other script’s “More” menu. If the overlay argument is false (default), the script’s visuals occupy a separate chart pane by default.

## ​overlay​, ​scale​, and ​behind_chart​ (cont. 1)

The scale parameter defines the location of the script’s price scale and the scaling behavior of the script’s plots and drawings. The possible arguments are [scale.left](https://www.tradingview.com/pine-script-reference/v6/#const_scale.left), [scale.right](https://www.tradingview.com/pine-script-reference/v6/#const_scale.right), and [scale.none](https://www.tradingview.com/pine-script-reference/v6/#const_scale.none). The behaviors associated with this parameter are as follows:
- If the declaration statement includes any scale argument, the script scales its visuals independently to fit the vertical range of the pane that it occupies.
- If the argument is [scale.left](https://www.tradingview.com/pine-script-reference/v6/#const_scale.left) or [scale.right](https://www.tradingview.com/pine-script-reference/v6/#const_scale.right), and the script overlays on an existing pane, the script adds a separate scale for its visuals on the specified side of that pane.
- If the script occupies a separate pane, an argument of [scale.left](https://www.tradingview.com/pine-script-reference/v6/#const_scale.left) or [scale.right](https://www.tradingview.com/pine-script-reference/v6/#const_scale.right) moves that pane’s scale to the specified side without creating a new scale.
- If the argument is [scale.none](https://www.tradingview.com/pine-script-reference/v6/#const_scale.none), which is valid only if the overlay argument is true, the script displays plotted numbers directly on the scale of an existing pane without creating a new scale. If the user moves the script to a separate pane, the script displays values on a new price scale in that pane.
- If the statement does not include a scale argument, the script uses the main price scale for the pane it occupies, and it does not scale its visuals separately if it overlays on an existing pane.
