---
title: "list-enabled-baselines"
category: cli
audience: agent
tags: ["aws-cli-controltower"]
source_url: https://docs.aws.amazon.com/cli/latest/reference/controltower/list-enabled-baselines.html
last_reviewed: 2026-11-25
verified_against: "aws-cli-controltower snapshot Needs verification 2026-11-25"
task: "Use list-enabled-baselines."
relates_to:
  - by-subject/aws-cli-controltower/cli/aws-cli-controltower-cli-latest-reference-controltower-list-enabled-baselines-2.md
---

# list-enabled-baselines

> Source: https://docs.aws.amazon.com/cli/latest/reference/controltower/list-enabled-baselines.html · Verified against: aws-cli-controltower snapshot Needs verification 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use list-enabled-baselines.

## Description

Returns a list of summaries describing EnabledBaseline resources. You can filter the list by the corresponding Baseline or Target of the EnabledBaseline resources. For usage examples, see  the Amazon Web Services Control Tower User Guide [https://docs.aws.amazon.com/controltower/latest/userguide/baseline-api-examples](https://docs.aws.amazon.com/controltower/latest/userguide/baseline-api-examples).html__ .

See also: [AWS API Documentation](https://docs.aws.amazon.com/goto/WebAPI/controltower-2018-05-10/ListEnabledBaselines)

list-enabled-baselines is a paginated operation. Multiple API calls may be issued in order to retrieve the entire data set of results. You can disable pagination by providing the --no-paginate argument. When using --output text and the --query argument on a paginated response, the --query argument must extract data from the results of the following query expressions: enabledBaselines

## Synopsis

```
  list-enabled-baselines
[--filter <value>]
[--include-children | --no-include-children]
[--starting-token <value>]
[--page-size <value>]
[--max-items <value>]
[--cli-input-json | --cli-input-yaml]
[--generate-cli-skeleton <value>]
[--debug]
[--endpoint-url <value>]
[--no-verify-ssl]
[--no-paginate]
[--output <value>]
[--query <value>]
[--profile <value>]
[--region <value>]
[--version <value>]
[--color <value>]
[--no-sign-request]
[--ca-bundle <value>]
[--cli-read-timeout <value>]
[--cli-connect-timeout <value>]
[--cli-binary-format <value>]
[--no-cli-pager]
[--cli-auto-prompt]
[--no-cli-auto-prompt]
[--cli-error-format <value>]
[--help]

```

## Options

--filter (structure)

A filter applied on the ListEnabledBaseline operation. Allowed filters are baselineIdentifiers and targetIdentifiers . The filter can be applied for either, or both.

targetIdentifiers -> (list)

Identifiers for the targets of the Baseline filter operation.

Constraints:
- min: 1
- max: 5

(string)

Constraints:
- min: 20
- max: 2048
- pattern: arn:aws[0-9a-zA-Z_\-:\/]+

baselineIdentifiers -> (list)

Identifiers for the Baseline objects returned as part of the filter operation.

Constraints:
- min: 1
- max: 5

(string)

Constraints:
- min: 20
- max: 2048
- pattern: arn:aws[0-9a-zA-Z_\-:\/]+

parentIdentifiers -> (list)

An optional filter that sets up a list of parentIdentifiers to filter the results of the ListEnabledBaseline output.

Constraints:
- min: 1
- max: 5

(string)

Constraints:
- min: 20
- max: 2048
- pattern: arn:aws[0-9a-zA-Z_\-:\/]+

statuses -> (list)

A list of EnablementStatus items.

Constraints:
- min: 1
- max: 1

(string)

Possible values:
- SUCCEEDED
- FAILED
- UNDER_CHANGE

inheritanceDriftStatuses -> (list)

A list of EnabledBaselineDriftStatus items for enabled baselines.

Constraints:
- min: 1
- max: 1

(string)

Possible values:
- IN_SYNC
- DRIFTED

sourceDriftStatuses -> (list)

A list of EnabledBaselineDriftStatus items for enabled baselines.

Constraints:
- min: 1
- max: 1

(string)

Possible values:
- IN_SYNC
- DRIFTED

Shorthand Syntax:

```
targetIdentifiers=string,string,baselineIdentifiers=string,string,parentIdentifiers=string,string,statuses=string,string,inheritanceDriftStatuses=string,string,sourceDriftStatuses=string,string

```

JSON Syntax:

```
{
  "targetIdentifiers": ["string", ...],
  "baselineIdentifiers": ["string", ...],
  "parentIdentifiers": ["string", ...],
  "statuses": ["SUCCEEDED"|"FAILED"|"UNDER_CHANGE", ...],
  "inheritanceDriftStatuses": ["IN_SYNC"|"DRIFTED", ...],
  "sourceDriftStatuses": ["IN_SYNC"|"DRIFTED", ...]
}

```

--include-children | --no-include-children (boolean)
