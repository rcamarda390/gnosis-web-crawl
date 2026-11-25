---
title: "3commas-api mcp--tools--edit_grid_bot"
category: general
audience: agent
tags: ["3commas-api"]
source_url: https://trade.3commas.io/docs/mcp/tools/edit_grid_bot
last_reviewed: 2026-11-25
verified_against: "trade.3commas.io/docs snapshot 2026-11-25"
task: "Use 3commas-api mcp--tools--edit_grid_bot."
relates_to:
  - by-subject/3commas-api/general/3commas-api-mcp-tools-edit-grid-bot-2.md
---

# 3commas-api mcp--tools--edit_grid_bot

> Source: https://trade.3commas.io/docs/mcp/tools/edit_grid_bot · Verified against: trade.3commas.io/docs snapshot 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use 3commas-api mcp--tools--edit_grid_bot.

### Description

Based on: /docs/rest-api/patch-grid-bot-edit

Edit a Grid Bot by code. Send the complete settings payload required by the cabinet form. Check the REST API reference for conditional settings and field rules. This tool runs on 3Commas.

For grid spacing, use gridPercentStep: 1% Profit per grid in the cabinet is 0.01 in the request.
The server refreshes the pair price and calculates the nearest levels and level count before validating the edit.

Required permission: grid_bot:write.

Prompt example

Edit my Grid Bot with code bot-code. Ask me to confirm the full settings.

### Input Schema
