---
title: "list-enabled-controls: Options (cont. 1)"
category: cli
audience: agent
tags: ["aws-cli-controltower"]
source_url: https://docs.aws.amazon.com/cli/latest/reference/controltower/list-enabled-controls.html
last_reviewed: 2026-11-25
verified_against: "aws-cli-controltower snapshot Needs verification 2026-11-25"
task: "Use list-enabled-controls: Options (cont. 1)."
relates_to:
  - by-subject/aws-cli-controltower/cli/aws-cli-controltower-cli-latest-reference-controltower-list-enabled-controls.md
  - by-subject/aws-cli-controltower/cli/aws-cli-controltower-cli-latest-reference-controltower-list-enabled-controls-3.md
---

# list-enabled-controls

> Source: https://docs.aws.amazon.com/cli/latest/reference/controltower/list-enabled-controls.html · Verified against: aws-cli-controltower snapshot Needs verification 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use list-enabled-controls: Options (cont. 1).

## Options (cont. 1)

```
controlIdentifiers=string,string,statuses=string,string,driftStatuses=string,string,parentIdentifiers=string,string,inheritanceDriftStatuses=string,string,resourceDriftStatuses=string,string

```

JSON Syntax:

```
{
  "controlIdentifiers": ["string", ...],
  "statuses": ["SUCCEEDED"|"FAILED"|"UNDER_CHANGE", ...],
  "driftStatuses": ["DRIFTED"|"IN_SYNC"|"NOT_CHECKING"|"UNKNOWN", ...],
  "parentIdentifiers": ["string", ...],
  "inheritanceDriftStatuses": ["DRIFTED"|"IN_SYNC"|"NOT_CHECKING"|"UNKNOWN", ...],
  "resourceDriftStatuses": ["DRIFTED"|"IN_SYNC"|"NOT_CHECKING"|"UNKNOWN", ...]
}

```

--include-children | --no-include-children (boolean)

Specifies whether to include enabled controls from child organizational units and child accounts in the response.

--starting-token (string)

A token to specify where to start paginating. This is the NextToken from a previously truncated response.

For usage examples, see [Pagination](https://docs.aws.amazon.com/cli/latest/userguide/pagination.html) in the AWS Command Line Interface User Guide .

--page-size (integer)

The size of each page to get in the AWS service call. This does not affect the number of items returned in the command’s output. Setting a smaller page size results in more calls to the AWS service, retrieving fewer items in each call. This can help prevent the AWS service calls from timing out.

For usage examples, see [Pagination](https://docs.aws.amazon.com/cli/latest/userguide/pagination.html) in the AWS Command Line Interface User Guide .

Constraints:
- min: 1
- max: 200

--max-items (integer)

The total number of items to return in the command’s output. If the total number of items available is more than the value specified, a NextToken is provided in the command’s output. To resume pagination, provide the NextToken value in the starting-token argument of a subsequent command. Do not use the NextToken response element directly outside of the AWS CLI.

## Options (cont. 2)

For usage examples, see [Pagination](https://docs.aws.amazon.com/cli/latest/userguide/pagination.html) in the AWS Command Line Interface User Guide .

--cli-input-json | --cli-input-yaml (string) Reads arguments from the JSON string provided. The JSON string follows the format provided by --generate-cli-skeleton. If other arguments are provided on the command line, those values will override the JSON-provided values. It is not possible to pass arbitrary binary values using a JSON-provided value as the string will be taken literally. This may not be specified along with --cli-input-yaml.

--generate-cli-skeleton (string) Prints a JSON skeleton to standard output without sending an API request. If provided with no value or the value input, prints a sample input JSON that can be used as an argument for --cli-input-json. Similarly, if provided yaml-input it will print a sample input YAML that can be used with --cli-input-yaml. If provided with the value output, it validates the command inputs and returns a sample output JSON for that command. The generated JSON skeleton is not stable between versions of the AWS CLI and there are no backwards compatibility guarantees in the JSON skeleton generated.
