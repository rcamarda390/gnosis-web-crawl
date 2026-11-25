---
title: "3commas-api rest-api--changelog"
category: general
audience: agent
tags: ["3commas-api"]
source_url: https://trade.3commas.io/docs/rest-api/changelog
last_reviewed: 2026-11-25
verified_against: "trade.3commas.io/docs snapshot 2026-11-25"
task: "Use 3commas-api rest-api--changelog."
relates_to:
---

# 3commas-api rest-api--changelog

> Source: https://trade.3commas.io/docs/rest-api/changelog · Verified against: trade.3commas.io/docs snapshot 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use 3commas-api rest-api--changelog.

### 20.11.2026

* DCA Bot switch pause, Grid Bot stop and Grid Bot restart no longer need a 2FA code, even when Trading 2FA is on. twoFactorCode is still accepted but ignored, and the responses are always {"paused": …}, {"stopped": …} and {"restarted": true} (never 2faComplete).
* Creating or editing an API key in the cabinet now asks for a 2FA code when Trading 2FA is on.

### 03.11.2026

## 3commas-api rest-api--changelog (continued 1)

* Added Signal Bot, DCA Bot and Grid Bot Open API permissions: signal_bot:read, signal_bot:write, dca_bot:read, dca_bot:write, grid_bot:read and grid_bot:write.
* Added bot settings endpoints:
  + Signal Bot: create, edit, delete, get, list.
  + DCA Bot: create, edit, delete, get, list.
  + Grid Bot: create, edit, delete, get, list.
* Added bot action and monitoring endpoints:
  + Signal Bot: start, stop, close all positions, live positions, position history, signal logs and daily statistics.
  + DCA Bot: pause or resume, close all positions, live positions and position history.
  + Grid Bot: stop, restart, close all positions, live positions, position history and webhook signal logs.
* Added Signal Bot and webhook Grid Bot alert-template endpoints. They return the external webhook URL and bot-specific action codes or JSON bodies shown in the cabinet Alerts panel.
* Added the Scale Position data and scale-action endpoints. The data response now documents profile balances, supported position units and ticker fields.
* Updated bot request and response schemas:
  + DCA Bot requires exactly one take-profit target. Its priceDeviation must be positive and its portfolio must be 1.
  + DCA indicator timeframe defaults to 15 minutes; default supported values are 1, 15 and 60 minutes. Deployments can configure a different list.
  + Grid Bot Open API calculates initPrice, adjacent grid levels and grid-level count from the current price and gridPercentStep; callers no longer send these calculated fields.
  + Grid Bot PnL take-profit, stop-loss and trailing-stop thresholds are always USD amounts.
  + Grid Bot midPrice behavior is documented for Interval, Infinite and two-way grids.
  + Signal Bot alert format and source behavior, and all newly exposed bot fields, now include field-level descriptions.

## 3commas-api rest-api--changelog (continued 2)

* Clarified live-position response fields: currentPosition is price PnL in percentage points, while price is the weighted average entry reference price after fills. The response also documents the volume and PnL fields needed to reproduce the cabinet's USD PnL calculation.

### 20.10.2026

* New entry order type best_bid_ask_limit support for orderType field;
  See more in Trade
  + New order type settings field orderTypeSettings that allows you to configure selected order type additional settings
  + Allowed order types settings schemas
    - EntryOrderTypeSettings
* New exit order type best_bid_ask_limit support for takeProfitOrderType and stopLossOrderType fields;
  See more in Trade and Edit
  + New order type settings fields takeProfitOrderTypeSettings and stopLossOrderTypeSettings,
    that allows you to configure selected order type additional settings
  + Allowed order types settings schemas
    - ExitOrderTypeSettings

### 08.09.2026

* Add Get exchange families endpoint.
* Add Create API Profile endpoint.
* Add Edit API Profile endpoint.
* Add Delete API Profile endpoint.
* Get API profiles endpoint - the response also contains the master profile code to which the profile belongs.

### 20.05.2026

* ProfileStrategy new fields added: multiplier, initialEntryAmount.
* BloFin exchange support
  + USDT-M and Coin-M Futures markets

### 22.04.2026

* The allowed range for extraOrderVolumeMultiplier has been updated from [1-10] to [0.1-10].
* When applyDcaForFirstSafetyOrder is set to true, extraOrderDeviationMultiplier is now applied beginning with the first safety order.
  + *DCA strategies created before this update will continue operating under the previous logic.*
* The maximum number of takeProfits targets has been increased from 6 to 10.
