---
title: "3commas-api mcp--changelog"
category: general
audience: agent
tags: ["3commas-api"]
source_url: https://trade.3commas.io/docs/mcp/changelog
last_reviewed: 2026-11-25
verified_against: "trade.3commas.io/docs snapshot 2026-11-25"
task: "Use 3commas-api mcp--changelog."
relates_to:
---

# 3commas-api mcp--changelog

> Source: https://trade.3commas.io/docs/mcp/changelog · Verified against: trade.3commas.io/docs snapshot 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use 3commas-api mcp--changelog.

### 20.11.2026

* switch_dca_bot_pause, stop_grid_bot and restart_grid_bot no longer take twoFactorCode and never ask for a 2FA code, even when Trading 2FA is on.
* Creating or editing an MCP / API key in the cabinet now asks for a 2FA code when Trading 2FA is on.

### 11.11.2026

* DCA Bot creation and editing no longer accept contracts as amountPerTradeType. Derivative DCA Bots accept quote, $, or percents.
* DCA Bot orderType now lists limit when limit entries are available for the account, alongside market and best_bid_ask_limit.
* Grid Bot creation and editing accept only quote or percents as amountPerTradeType, matching the cabinet form.
* Signal Bot creation and editing no longer accept stop_limit as orderType. Use market, limit, or best_bid_ask_limit.

### 20.10.2026

* New entry order type best_bid_ask_limit support for orderType field;
  See more in Place Strategy Trade Tool
  + New order type settings field orderTypeSettings that allows you to configure selected order type additional settings
* New exit order type best_bid_ask_limit support for takeProfitOrderType and stopLossOrderType fields;
  See more in Place Strategy Trade Tool and Edit Strategy Trade Tool
  + New order type settings fields takeProfitOrderTypeSettings and stopLossOrderTypeSettings,
    that allows you to configure selected order type additional settings

### 08.09.2026

* Add Get exchange families tool.
* Add Create API Profile tool.
* Add Edit API Profile tool.
* Add Delete API Profile tool.
* Get API profiles tool - the response also contains the master profile code to which the profile belongs.

* 20.11.2026
* 11.11.2026
* 20.10.2026
* 08.09.2026
