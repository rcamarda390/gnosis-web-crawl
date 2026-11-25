---
title: "list-enabled-controls"
category: cli
audience: agent
tags: ["aws-cli-controltower"]
source_url: https://docs.aws.amazon.com/cli/latest/reference/controltower/list-enabled-controls.html
last_reviewed: 2026-11-25
verified_against: "aws-cli-controltower snapshot Needs verification 2026-11-25"
task: "Use list-enabled-controls."
relates_to:
  - by-subject/aws-cli-controltower/cli/aws-cli-controltower-cli-latest-reference-controltower-list-enabled-controls-2.md
---

# list-enabled-controls

> Source: https://docs.aws.amazon.com/cli/latest/reference/controltower/list-enabled-controls.html · Verified against: aws-cli-controltower snapshot Needs verification 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use list-enabled-controls.

## Description

Lists the controls enabled by Amazon Web Services Control Tower on the specified organizational unit and the accounts it contains. For usage examples, see the  Controls Reference Guide [https://docs.aws.amazon.com/controltower/latest/controlreference/control-api-examples-short](https://docs.aws.amazon.com/controltower/latest/controlreference/control-api-examples-short).html__ .

See also: [AWS API Documentation](https://docs.aws.amazon.com/goto/WebAPI/controltower-2018-05-10/ListEnabledControls)

list-enabled-controls is a paginated operation. Multiple API calls may be issued in order to retrieve the entire data set of results. You can disable pagination by providing the --no-paginate argument. When using --output text and the --query argument on a paginated response, the --query argument must extract data from the results of the following query expressions: enabledControls

## Synopsis

```
  list-enabled-controls
[--target-identifier <value>]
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

--target-identifier (string)

The ARN of the target. The value depends on the target type:
- Organizational unit (OU) – Specify the ARN of the OU.
- Account – Specify the ARN of the account.

For information on how to find the targetIdentifier , see [the overview page](https://docs.aws.amazon.com/controltower/latest/APIReference/Welcome.html) .

Constraints:
- min: 20
- max: 2048
- pattern: arn:aws[0-9a-zA-Z_\-:\/]+

--filter (structure)

An input filter for the ListEnabledControls API that lets you select the types of control operations to view.

controlIdentifiers -> (list)

The set of controlIdentifier returned by the filter.

Constraints:
- min: 1
- max: 1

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

driftStatuses -> (list)

A list of DriftStatus items.

Constraints:
- min: 1
- max: 1

(string)

Possible values:
- DRIFTED
- IN_SYNC
- NOT_CHECKING
- UNKNOWN

parentIdentifiers -> (list)

Filters enabled controls by their parent control identifiers, allowing you to find child controls of specific parent controls.

Constraints:
- min: 1
- max: 1

(string)

Constraints:
- min: 20
- max: 2048
- pattern: arn:aws[0-9a-zA-Z_\-:\/]+

inheritanceDriftStatuses -> (list)

Filters enabled controls by their inheritance drift status, allowing you to find controls with specific inheritance-related drift conditions.

Constraints:
- min: 1
- max: 1

(string)

Possible values:
- DRIFTED
- IN_SYNC
- NOT_CHECKING
- UNKNOWN

resourceDriftStatuses -> (list)

Filters enabled controls by their resource drift status, allowing you to find controls with specific resource-related drift conditions.

Constraints:
- min: 1
- max: 1

(string)

Possible values:
- DRIFTED
- IN_SYNC
- NOT_CHECKING
- UNKNOWN

Shorthand Syntax:
