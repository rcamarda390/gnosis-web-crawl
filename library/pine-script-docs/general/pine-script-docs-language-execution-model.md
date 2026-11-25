---
title: "Execution model"
category: general
audience: agent
tags: ["pine-script-docs"]
source_url: https://www.tradingview.com/pine-script-docs/language/execution-model
last_reviewed: 2026-11-25
verified_against: "TradingView Pine Script v6 user manual snapshot 2026-10-26"
task: "Use Execution model."
relates_to:
  - by-subject/pine-script-docs/general/pine-script-docs-language-execution-model-2.md
---

# Execution model

> Source: https://www.tradingview.com/pine-script-docs/language/execution-model · Verified against: TradingView Pine Script v6 user manual snapshot 2026-10-26 · Last reviewed: 2026-11-25 · Task: Use Execution model.

## Introduction

Pine Script® relies on an event-driven, sequential execution model to control how a script’s compiled source code runs in charts, [alerts](by-subject/pine-script-docs/general/pine-script-docs-concepts-alerts.md), [Deep Backtesting](https://www.tradingview.com/support/solutions/43000666199-what-is-deep-backtesting/) mode, and the [Pine Screener](https://www.tradingview.com/support/solutions/43000742436-tradingview-pine-screener-key-features-and-requirements/).

In contrast to the traditional execution model of most programming languages, Pine’s runtime system executes a script repeatedly on the sequence of historical bars and realtime ticks in the dataset on which it runs, performing separate calculations for each bar as it progresses. After each execution on a closed bar, the necessary data from that execution becomes part of an internal [time series](by-subject/pine-script-docs/general/pine-script-docs-language-execution-model.md), and the script can use that data in its calculations on subsequent bars.

This combination of sequential executions and storage enables programmers to use minimal code to write scripts with dynamic calculations that advance across a dataset bar by bar.

The execution model and time series structure closely connect to the [type system](by-subject/pine-script-docs/general/pine-script-docs-language-type-system.md) – together, they define how a script behaves as it runs on a dataset. Although it’s possible to write simple scripts without understanding these foundational topics, learning about them and their nuances is key to becoming proficient in Pine Script.

## Introduction (cont. 1)

This page explains the execution model in two parts: [The basics](by-subject/pine-script-docs/general/pine-script-docs-language-execution-model.md) and [The details](by-subject/pine-script-docs/general/pine-script-docs-language-execution-model.md). The first part provides quick, actionable information about the model for beginners. The second part offers an advanced, in-depth breakdown of the model’s workings and unique behaviors. To make the most of the information on this page, we recommend that newcomers to Pine Script start with [The basics](by-subject/pine-script-docs/general/pine-script-docs-language-execution-model.md), learn about other topics in this manual, and then come back to this page for the advanced details.

## The basics

The following sections outline core principles of the execution model for beginners. If you are new to Pine Script, start here.
