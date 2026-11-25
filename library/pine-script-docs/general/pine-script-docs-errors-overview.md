---
title: "Overview"
category: general
audience: agent
tags: ["pine-script-docs"]
source_url: https://www.tradingview.com/pine-script-docs/errors/overview
last_reviewed: 2026-11-25
verified_against: "TradingView Pine Script v6 user manual snapshot 2026-10-26"
task: "Use Overview."
relates_to:
  - by-subject/pine-script-docs/general/pine-script-docs-errors-overview-2.md
---

# Overview

> Source: https://www.tradingview.com/pine-script-docs/errors/overview · Verified against: TradingView Pine Script v6 user manual snapshot 2026-10-26 · Last reviewed: 2026-11-25 · Task: Use Overview.

## Introduction

Pine Script® uses runtime errors, compilation errors, and compiler warnings to help prevent unintended or erroneous script behaviors:
-

Runtime errors occur under specific conditions as a script runs on a dataset. If a script encounters a runtime error while it executes on the chart, it stops executing and displays a red “exclamation point” icon in the status line. The user can click the icon to view the error message and the bar index on which the error occurred. Pine includes built-in runtime errors for invalid arguments in function calls, history-referencing operations with invalid offsets, and various other error conditions. Programmers can also define custom runtime errors for specific conditions in their scripts by using the [runtime.error()](https://www.tradingview.com/pine-script-reference/v6/#fun_runtime.error) function.
-

Compilation errors occur at compile time, before a script begins to run on a dataset. If a script contains invalid syntax or other issues that prevent compilation, the Pine Editor highlights the problematic code in red and displays an error message to indicate the cause. If the script is on the chart, users can also access the error message from the script’s status line.
-

Compiler warnings also occur before a script begins to run. In contrast to compilation errors, these warnings inform users about syntax that does not prevent compilation but can cause unintended results or behaviors. They can also occur for other reasons, such as using deprecated features or old Pine Script versions. The Pine Editor highlights code that causes a warning in orange, then displays a message outlining the issue and potential solutions. We recommend following the suggestions in compiler warnings to help ensure that a script works as intended.

This page provides an overview of the common runtime errors, compilation errors, and warnings described in the User Manual’s “Errors and warnings” section.

## Introduction (cont. 1)

TipYou can also find information about other errors and warnings for specific features on the pages that describe those features in the User Manual. For example, the sections in the [Type system](by-subject/pine-script-docs/general/pine-script-docs-language-type-system.md) page include details about common type-related errors.

## Error reference table

The reference table below lists the current errors and warnings documented in this section of the User Manual. The codes in the “Error/warning code” column link to the pages that contain detailed information about the issues and possible solutions.

NoteThis list is not exhaustive. New pages for other common errors and warnings will likely be added over time.
