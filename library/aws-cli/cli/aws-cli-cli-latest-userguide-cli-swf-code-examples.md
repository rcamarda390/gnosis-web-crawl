---
title: "Amazon SWF examples using AWS CLI"
category: cli
audience: agent
tags: ["aws-cli"]
source_url: https://docs.aws.amazon.com/cli/latest/userguide/cli_swf_code_examples.md
last_reviewed: 2026-11-25
verified_against: "AWS CLI v2 user guide snapshot 2026-11-25"
task: "Use Amazon SWF examples using AWS CLI."
relates_to:
  - by-subject/aws-cli/cli/aws-cli-cli-latest-userguide-cli-swf-code-examples-2.md
---

# Amazon SWF examples using AWS CLI

> Source: https://docs.aws.amazon.com/cli/latest/userguide/cli_swf_code_examples.md · Verified against: AWS CLI v2 user guide snapshot 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use Amazon SWF examples using AWS CLI.

The following code examples show you how to perform actions and implement common scenarios by using the AWS Command Line Interface with Amazon SWF.

*Actions* are code excerpts from larger programs and must be run in context. While actions show you how to call individual service functions, you can see actions in context in their related scenarios.

Each example includes a link to the complete source code, where you can find instructions on how to set up and run the code in context.

Topics
+ Actions

## Actions

<a name="actions"></a>

## count-closed-workflow-executions

<a name="swf_CountClosedWorkflowExecutions_cli_topic"></a>

The following code example shows how to use count-closed-workflow-executions.

AWS CLI
To count closed workflow executions
The following count-closed-workflow-executions example retrieves the number of closed workflow executions for a given domain. You can specify filters to count specific classes of executions.
The --domain and *either* --close-time-filter or --start-time-filter arguments are required. All other arguments are optional.

```
aws swf count-closed-workflow-executions \
    --domain {{DataFrobtzz}} \
    --close-time-filter "{ \"latestDate\" : 1377129600, \"oldestDate\" : 1370044800 }"
```
Output:

```
{
    "count": 2,
    "truncated": false
}
```
If "truncated" is true, then "count" represents the maximum number that can be returned by Amazon SWF. Any further results are truncated.
To reduce the number of results returned, you can:
modify the --close-time-filter or --start-time-filter values to narrow the time range that is searched. Eachof these is mutually exclusive: You can specify *only one of these* in a request.use the --close-status-filter, --execution-filter, --tag-filter or --type-filter arguments to furtherfilter the results. However, these arguments are also mutually exclusive.
For more information, see [Workflow execution closure in Amazon SWF](https://docs.aws.amazon.com/amazonswf/latest/developerguide/swf-dev-workflow-exec-closure.html) in the *Amazon Simple Workflow Service Developer Guide*.
+  For API details, see [CountClosedWorkflowExecutions](https://awscli.amazonaws.com/v2/documentation/api/latest/reference/swf/count-closed-workflow-executions.html) in *AWS CLI Command Reference*.

## count-open-workflow-executions

<a name="swf_CountOpenWorkflowExecutions_cli_topic"></a>

The following code example shows how to use count-open-workflow-executions.

AWS CLI
To count open workflow executions
The following count-open-workflow-executions example retrieves the number of open workflow executions for a given domain. You can specify filters to count specific classes of executions.
The --domain and --start-time-filter arguments are required. All other arguments are optional.

```
aws swf count-open-workflow-executions \
    --domain {{DataFrobtzz}} \
    --start-time-filter "{ \"latestDate\" : 1377129600, \"oldestDate\" : 1370044800 }"
```
Output:

```
{
    "count": 4,
    "truncated": false
}
```
If "truncated" is true, then "count" represents the maximum number that can be returned by Amazon SWF. Any further results are truncated.
To reduce the number of results returned, you can:
modify the --start-time-filter values to narrow the time range that is searched.use the --close-status-filter, --execution-filter, --tag-filter or --type-filter arguments to furtherfilter the results. Each of these is mutually exclusive: You can specify *only one of these* in a request.
For more information, see [Life cycle of a Amazon SWF workflow](https://docs.aws.amazon.com/amazonswf/latest/developerguide/swf-dev-workflow-exec-lifecycle.html) in the *Amazon Simple Workflow Service Developer Guide*.
+  For API details, see [CountOpenWorkflowExecutions](https://awscli.amazonaws.com/v2/documentation/api/latest/reference/swf/count-open-workflow-executions.html) in *AWS CLI Command Reference*.
