---
title: "DAX examples using AWS CLI: describe-events"
category: cli
audience: agent
tags: ["aws-cli"]
source_url: https://docs.aws.amazon.com/cli/latest/userguide/cli_dax_code_examples.md
last_reviewed: 2026-11-25
verified_against: "AWS CLI v2 user guide snapshot 2026-11-25"
task: "Use DAX examples using AWS CLI: describe-events."
relates_to:
  - by-subject/aws-cli/cli/aws-cli-cli-latest-userguide-cli-dax-code-examples.md
  - by-subject/aws-cli/cli/aws-cli-cli-latest-userguide-cli-dax-code-examples-4.md
  - by-subject/aws-cli/cli/aws-cli-cli-latest-userguide-cli-dax-code-examples-6.md
---

# DAX examples using AWS CLI

> Source: https://docs.aws.amazon.com/cli/latest/userguide/cli_dax_code_examples.md · Verified against: AWS CLI v2 user guide snapshot 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use DAX examples using AWS CLI: describe-events.

## describe-events

<a name="dax_DescribeEvents_cli_topic"></a>

The following code example shows how to use describe-events.

AWS CLI
To return all events related to DAX clusters and parameter groups
The following describe-events example displays details of events that are related to DAX clusters and parameter groups.

```
aws dax describe-events
```
Output:

```
{
    "Events": [
        {
            "SourceName": "daxcluster",
            "SourceType": "CLUSTER",
            "Message": "Cluster deleted.",
            "Date": 1576702736.706
        },
        {
            "SourceName": "daxcluster",
            "SourceType": "CLUSTER",
            "Message": "Removed node daxcluster-b.",
            "Date": 1576702691.738
        },
        {
            "SourceName": "daxcluster",
            "SourceType": "CLUSTER",
            "Message": "Removed node daxcluster-a.",
            "Date": 1576702633.498
        },
        {
            "SourceName": "daxcluster",
            "SourceType": "CLUSTER",
            "Message": "Removed node daxcluster-c.",
            "Date": 1576702631.329
        },
        {
            "SourceName": "daxcluster",
            "SourceType": "CLUSTER",
            "Message": "Cluster created.",
            "Date": 1576626560.057
        }
    ]
}
```
For more information, see [Managing DAX Clusters](https://docs.aws.amazon.com/amazondynamodb/latest/developerguide/DAX.cluster-management.html) in the *Amazon DynamoDB Developer Guide*.
+  For API details, see [DescribeEvents](https://awscli.amazonaws.com/v2/documentation/api/latest/reference/dax/describe-events.html) in *AWS CLI Command Reference*.

## describe-parameter-groups

<a name="dax_DescribeParameterGroups_cli_topic"></a>

The following code example shows how to use describe-parameter-groups.

AWS CLI
To describe the parameter groups defined in DAX
The following describe-parameter-groups example retrieves details about the parameter groups that are defined in DAX.

```
aws dax describe-parameter-groups
```
Output:

```
{
    "ParameterGroups": [
        {
            "ParameterGroupName": "default.dax1.0",
            "Description": "Default parameter group for dax1.0"
        }
    ]
}
```
For more information, see [Managing DAX Clusters](https://docs.aws.amazon.com/amazondynamodb/latest/developerguide/DAX.cluster-management.html) in the *Amazon DynamoDB Developer Guide*.
+  For API details, see [DescribeParameterGroups](https://awscli.amazonaws.com/v2/documentation/api/latest/reference/dax/describe-parameter-groups.html) in *AWS CLI Command Reference*.
