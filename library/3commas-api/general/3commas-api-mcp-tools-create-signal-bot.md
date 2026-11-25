---
title: "3commas-api mcp--tools--create_signal_bot"
category: general
audience: agent
tags: ["3commas-api"]
source_url: https://trade.3commas.io/docs/mcp/tools/create_signal_bot
last_reviewed: 2026-11-25
verified_against: "trade.3commas.io/docs snapshot 2026-11-25"
task: "Use 3commas-api mcp--tools--create_signal_bot."
relates_to:
  - by-subject/3commas-api/general/3commas-api-mcp-tools-create-signal-bot-2.md
---

# 3commas-api mcp--tools--create_signal_bot

> Source: https://trade.3commas.io/docs/mcp/tools/create_signal_bot · Verified against: trade.3commas.io/docs snapshot 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use 3commas-api mcp--tools--create_signal_bot.

### Description

Based on: /docs/rest-api/post-signal-bot-create

Create a Signal Bot using the same settings and validation as the cabinet form. Check the REST API reference for conditional settings and field rules. The response includes the saved bot code. This tool runs on 3Commas.

Required permission: signal_bot:write.

Prompt example

Create a Signal Bot with DCA mode Order Averaging and cost averaging by quote. Ask me for any other required settings.

For this request, use applyDcaForFirstSafetyOrder: true and extraOrderCostAveraging: "quote". The UI's Bot start condition is signalSource; its Form/JSON settings switch controls alertSettingsType.

### Input Schema
