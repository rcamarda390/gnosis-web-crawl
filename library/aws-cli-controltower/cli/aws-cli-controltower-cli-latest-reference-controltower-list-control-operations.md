---
title: "list-control-operations"
category: cli
audience: agent
tags: ["aws-cli-controltower"]
source_url: https://docs.aws.amazon.com/cli/latest/reference/controltower/list-control-operations.html
last_reviewed: 2026-11-25
verified_against: "aws-cli-controltower snapshot Needs verification 2026-11-25"
task: "Use list-control-operations."
relates_to:
  - by-subject/aws-cli-controltower/cli/aws-cli-controltower-cli-latest-reference-controltower-list-control-operations-2.md
---

# list-control-operations

> Source: https://docs.aws.amazon.com/cli/latest/reference/controltower/list-control-operations.html · Verified against: aws-cli-controltower snapshot Needs verification 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use list-control-operations.

## Description

Provides a list of operations in progress or queued. For usage examples, see [ListControlOperation examples](https://docs.aws.amazon.com/controltower/latest/controlreference/control-api-examples-short.html#list-control-operations-api-examples) .

See also: [AWS API Documentation](https://docs.aws.amazon.com/goto/WebAPI/controltower-2018-05-10/ListControlOperations)

list-control-operations is a paginated operation. Multiple API calls may be issued in order to retrieve the entire data set of results. You can disable pagination by providing the --no-paginate argument. When using --output text and the --query argument on a paginated response, the --query argument must extract data from the results of the following query expressions: controlOperations

## Synopsis

```
  list-control-operations
[--filter <value>]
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

An input filter for the ListControlOperations API that lets you select the types of control operations to view.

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

targetIdentifiers -> (list)

The set of targetIdentifier objects returned by the filter.

Constraints:
- min: 1
- max: 1

(string)

Constraints:
- min: 20
- max: 2048
- pattern: arn:aws[0-9a-zA-Z_\-:\/]+

enabledControlIdentifiers -> (list)

The set controlIdentifier of enabled controls selected by the filter.

Constraints:
- min: 1
- max: 1

(string)

Constraints:
- min: 20
- max: 2048
- pattern: arn:aws[0-9a-zA-Z_\-:\/]+

statuses -> (list)

Lists the status of control operations.

Constraints:
- min: 1
- max: 1

(string)

Possible values:
- SUCCEEDED
- FAILED
- IN_PROGRESS

controlOperationTypes -> (list)

The set of ControlOperation objects returned by the filter.

Constraints:
- min: 1
- max: 1

(string)

Possible values:
- ENABLE_CONTROL
- DISABLE_CONTROL
- UPDATE_ENABLED_CONTROL
- RESET_ENABLED_CONTROL

Shorthand Syntax:

```
controlIdentifiers=string,string,targetIdentifiers=string,string,enabledControlIdentifiers=string,string,statuses=string,string,controlOperationTypes=string,string

```

JSON Syntax:

```
{
  "controlIdentifiers": ["string", ...],
  "targetIdentifiers": ["string", ...],
  "enabledControlIdentifiers": ["string", ...],
  "statuses": ["SUCCEEDED"|"FAILED"|"IN_PROGRESS", ...],
  "controlOperationTypes": ["ENABLE_CONTROL"|"DISABLE_CONTROL"|"UPDATE_ENABLED_CONTROL"|"RESET_ENABLED_CONTROL", ...]
}

```

--starting-token (string)

A token to specify where to start paginating. This is the NextToken from a previously truncated response.

For usage examples, see [Pagination](https://docs.aws.amazon.com/cli/latest/userguide/pagination.html) in the AWS Command Line Interface User Guide .

--page-size (integer)
