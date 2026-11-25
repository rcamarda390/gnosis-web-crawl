---
title: "list-landing-zone-operations"
category: cli
audience: agent
tags: ["aws-cli-controltower"]
source_url: https://docs.aws.amazon.com/cli/latest/reference/controltower/list-landing-zone-operations.html
last_reviewed: 2026-11-25
verified_against: "aws-cli-controltower snapshot Needs verification 2026-11-25"
task: "Use list-landing-zone-operations."
relates_to:
  - by-subject/aws-cli-controltower/cli/aws-cli-controltower-cli-latest-reference-controltower-list-landing-zone-operations-2.md
---

# list-landing-zone-operations

> Source: https://docs.aws.amazon.com/cli/latest/reference/controltower/list-landing-zone-operations.html · Verified against: aws-cli-controltower snapshot Needs verification 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use list-landing-zone-operations.

## Description

Lists all landing zone operations from the past 90 days. Results are sorted by time, with the most recent operation first.

See also: [AWS API Documentation](https://docs.aws.amazon.com/goto/WebAPI/controltower-2018-05-10/ListLandingZoneOperations)

list-landing-zone-operations is a paginated operation. Multiple API calls may be issued in order to retrieve the entire data set of results. You can disable pagination by providing the --no-paginate argument. When using --output text and the --query argument on a paginated response, the --query argument must extract data from the results of the following query expressions: landingZoneOperations

## Synopsis

```
  list-landing-zone-operations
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

An input filter for the ListLandingZoneOperations API that lets you select the types of landing zone operations to view.

types -> (list)

The set of landing zone operation types selected by the filter.

Constraints:
- min: 1
- max: 1

(string)

Possible values:
- DELETE
- CREATE
- UPDATE
- RESET

statuses -> (list)

The statuses of the set of landing zone operations selected by the filter.

Constraints:
- min: 1
- max: 1

(string)

Possible values:
- SUCCEEDED
- FAILED
- IN_PROGRESS

Shorthand Syntax:

```
types=string,string,statuses=string,string

```

JSON Syntax:

```
{
  "types": ["DELETE"|"CREATE"|"UPDATE"|"RESET", ...],
  "statuses": ["SUCCEEDED"|"FAILED"|"IN_PROGRESS", ...]
}

```

--starting-token (string)

A token to specify where to start paginating. This is the NextToken from a previously truncated response.

For usage examples, see [Pagination](https://docs.aws.amazon.com/cli/latest/userguide/pagination.html) in the AWS Command Line Interface User Guide .

--page-size (integer)

The size of each page to get in the AWS service call. This does not affect the number of items returned in the command’s output. Setting a smaller page size results in more calls to the AWS service, retrieving fewer items in each call. This can help prevent the AWS service calls from timing out.

For usage examples, see [Pagination](https://docs.aws.amazon.com/cli/latest/userguide/pagination.html) in the AWS Command Line Interface User Guide .

Constraints:
- min: 1
- max: 100

--max-items (integer)

The total number of items to return in the command’s output. If the total number of items available is more than the value specified, a NextToken is provided in the command’s output. To resume pagination, provide the NextToken value in the starting-token argument of a subsequent command. Do not use the NextToken response element directly outside of the AWS CLI.
