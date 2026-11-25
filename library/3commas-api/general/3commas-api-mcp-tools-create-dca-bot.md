---
title: "3commas-api mcp--tools--create_dca_bot"
category: general
audience: agent
tags: ["3commas-api"]
source_url: https://trade.3commas.io/docs/mcp/tools/create_dca_bot
last_reviewed: 2026-11-25
verified_against: "trade.3commas.io/docs snapshot 2026-11-25"
task: "Use 3commas-api mcp--tools--create_dca_bot."
relates_to:
  - by-subject/3commas-api/general/3commas-api-mcp-tools-create-dca-bot-2.md
---

# 3commas-api mcp--tools--create_dca_bot

> Source: https://trade.3commas.io/docs/mcp/tools/create_dca_bot · Verified against: trade.3commas.io/docs snapshot 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use 3commas-api mcp--tools--create_dca_bot.

### Description

Based on: /docs/rest-api/post-dca-bot-create

Create a DCA Bot using the same settings and validation as the cabinet form. The create response does not include a new bot code; list bots to find it. Check the REST API reference for conditional settings and field rules. This tool runs on 3Commas.

Required permission: dca_bot:write.

Prompt example

Create a DCA Bot with DCA mode Order Averaging, 10 extra orders after the initial entry (extraOrderCount = 11) and 0.8% price deviation. Ask me for any other required settings.

The UI's DCA mode: Order Averaging means applyDcaForFirstSafetyOrder: true; Position Averaging means false. The UI's Price deviation of 0.8% means extraOrderDeviation: 0.008. The MCP input schema below lists the other UI names and API values.

Provide exactly one takeProfits target. Set priceDeviation to a positive fraction (2% = 0.02) and portfolio to 1.

### Input Schema
