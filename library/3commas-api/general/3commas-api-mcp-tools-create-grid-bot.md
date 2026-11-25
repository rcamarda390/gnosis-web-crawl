---
title: "3commas-api mcp--tools--create_grid_bot"
category: general
audience: agent
tags: ["3commas-api"]
source_url: https://trade.3commas.io/docs/mcp/tools/create_grid_bot
last_reviewed: 2026-11-25
verified_against: "trade.3commas.io/docs snapshot 2026-11-25"
task: "Use 3commas-api mcp--tools--create_grid_bot."
relates_to:
  - by-subject/3commas-api/general/3commas-api-mcp-tools-create-grid-bot-2.md
---

# 3commas-api mcp--tools--create_grid_bot

> Source: https://trade.3commas.io/docs/mcp/tools/create_grid_bot · Verified against: trade.3commas.io/docs snapshot 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use 3commas-api mcp--tools--create_grid_bot.

### Description

Based on: /docs/rest-api/post-grid-bot-create

Create a Grid Bot using the same settings and validation as the cabinet form. Check the REST API reference for conditional settings and field rules. The response includes the new bot code. This tool runs on 3Commas.

Required permission: grid_bot:write.

Prompt example

Create a Two-way Grid Bot with 1% profit per grid. Ask me for any other required settings.

Two-way in the UI means gridTradingType: "two_way" and gridMethod: "two_way"; 1% profit per grid means gridPercentStep: 0.01. Supply gridMarket as a tool input; MCP sends it as the query parameter required by the cabinet controller.

The server reads the current pair price and calculates the nearest grid levels and level count. For Interval grids, provide lowPrice and highPrice as the range.

### Input Schema
