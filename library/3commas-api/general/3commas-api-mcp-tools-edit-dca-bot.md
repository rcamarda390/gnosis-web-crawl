---
title: "3commas-api mcp--tools--edit_dca_bot"
category: general
audience: agent
tags: ["3commas-api"]
source_url: https://trade.3commas.io/docs/mcp/tools/edit_dca_bot
last_reviewed: 2026-11-25
verified_against: "trade.3commas.io/docs snapshot 2026-11-25"
task: "Use 3commas-api mcp--tools--edit_dca_bot."
relates_to:
  - by-subject/3commas-api/general/3commas-api-mcp-tools-edit-dca-bot-2.md
---

# 3commas-api mcp--tools--edit_dca_bot

> Source: https://trade.3commas.io/docs/mcp/tools/edit_dca_bot · Verified against: trade.3commas.io/docs snapshot 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use 3commas-api mcp--tools--edit_dca_bot.

### Description

Based on: /docs/rest-api/patch-dca-bot-edit

Edit a DCA Bot by code. Send the complete settings payload required by the cabinet form. Check the REST API reference for conditional settings and field rules. This tool runs on 3Commas.

Include exactly one takeProfits target with a positive priceDeviation and portfolio: 1.

Required permission: dca_bot:write.

Prompt example

Edit my DCA Bot with code bot-code. Ask me to confirm the full settings.

### Input Schema
