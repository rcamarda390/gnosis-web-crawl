---
title: "Application Signals examples using AWS CLI"
category: cli
audience: agent
tags: ["aws-cli"]
source_url: https://docs.aws.amazon.com/cli/latest/userguide/cli_application-signals_code_examples.md
last_reviewed: 2026-11-25
verified_against: "AWS CLI v2 user guide snapshot 2026-11-25"
task: "Use Application Signals examples using AWS CLI."
relates_to:
  - by-subject/aws-cli/cli/aws-cli-cli-latest-userguide-cli-application-signals-code-examples-2.md
---

# Application Signals examples using AWS CLI

> Source: https://docs.aws.amazon.com/cli/latest/userguide/cli_application-signals_code_examples.md · Verified against: AWS CLI v2 user guide snapshot 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use Application Signals examples using AWS CLI.

The following code examples show you how to perform actions and implement common scenarios by using the AWS Command Line Interface with Application Signals.

*Actions* are code excerpts from larger programs and must be run in context. While actions show you how to call individual service functions, you can see actions in context in their related scenarios.

Each example includes a link to the complete source code, where you can find instructions on how to set up and run the code in context.

Topics
+ Actions

## Actions

<a name="actions"></a>

## batch-get-service-level-objective-budget-report

<a name="application-signals_BatchGetServiceLevelObjectiveBudgetReport_cli_topic"></a>

The following code example shows how to use batch-get-service-level-objective-budget-report.

AWS CLI
To retrieve one or more service level objective (SLO) budget reports.
The following batch-get-service-level-objective-budget-report example retrieves one or more service level objective (SLO) budget reports.

```
aws application-signals batch-get-service-level-objective-budget-report \
    --timestamp {{1735059869}} \
    --slo-ids {{"arn:aws:application-signals:us-west-2:123456789012:slo/SLOName1"}} {{"arn:aws:application-signals:us-west-2:123456789012:slo/SLOName2"}}
```
Output:
