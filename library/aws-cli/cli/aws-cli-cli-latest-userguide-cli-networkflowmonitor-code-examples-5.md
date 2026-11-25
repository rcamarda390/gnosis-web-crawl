---
title: "Network Flow Monitor examples using AWS CLI: list-scopes"
category: cli
audience: agent
tags: ["aws-cli"]
source_url: https://docs.aws.amazon.com/cli/latest/userguide/cli_networkflowmonitor_code_examples.md
last_reviewed: 2026-11-25
verified_against: "AWS CLI v2 user guide snapshot 2026-11-25"
task: "Use Network Flow Monitor examples using AWS CLI: list-scopes."
relates_to:
  - by-subject/aws-cli/cli/aws-cli-cli-latest-userguide-cli-networkflowmonitor-code-examples.md
  - by-subject/aws-cli/cli/aws-cli-cli-latest-userguide-cli-networkflowmonitor-code-examples-4.md
  - by-subject/aws-cli/cli/aws-cli-cli-latest-userguide-cli-networkflowmonitor-code-examples-6.md
---

# Network Flow Monitor examples using AWS CLI

> Source: https://docs.aws.amazon.com/cli/latest/userguide/cli_networkflowmonitor_code_examples.md · Verified against: AWS CLI v2 user guide snapshot 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use Network Flow Monitor examples using AWS CLI: list-scopes.

## list-scopes

<a name="networkflowmonitor_ListScopes_cli_topic"></a>

The following code example shows how to use list-scopes.

AWS CLI
To retrieve a list of scopes
The following list-scopes example lists all scopes in the specified account.

```
aws networkflowmonitor list-scopes
```
Output:

```
{
    "scopes": [
        {
            "scopeId": "a1b2c3d4-5678-90ab-cdef-EXAMPLE11111",
            "status": "SUCCEEDED",
            "scopeArn": "arn:aws:networkflowmonitor:us-west-2:123456789012:scope/a1b2c3d4-5678-90ab-cdef-EXAMPLE11111"
        }
    ]
}
```
For more information, see [Components and features of Network Flow Monitor](https://docs.aws.amazon.com/AmazonCloudWatch/latest/monitoring/CloudWatch-NetworkFlowMonitor-components.html) in the *Amazon CloudWatch User Guide*.
+  For API details, see [ListScopes](https://awscli.amazonaws.com/v2/documentation/api/latest/reference/networkflowmonitor/list-scopes.html) in *AWS CLI Command Reference*.

## list-tags-for-resource

<a name="networkflowmonitor_ListTagsForResource_cli_topic"></a>

The following code example shows how to use list-tags-for-resource.

AWS CLI
To list the tags
The following list-tags-for-resource example returns all the tags associated with the specified resource.

```
aws networkflowmonitor list-tags-for-resource \
    --resource-arn {{arn:aws:networkflowmonitor:us-west-2:123456789012:monitor/Demo}}
```
Output:

```
{
    "tags": {
        "Value": "Production",
        "Key": "stack"
    }
}
```
For more information, see [Tagging your Amazon CloudWatch resources](https://docs.aws.amazon.com/AmazonCloudWatch/latest/monitoring/CloudWatch-Tagging.html) in the *Amazon CloudWatch User Guide*.
+  For API details, see [ListTagsForResource](https://awscli.amazonaws.com/v2/documentation/api/latest/reference/networkflowmonitor/list-tags-for-resource.html) in *AWS CLI Command Reference*.

## start-query-monitor-top-contributors

<a name="networkflowmonitor_StartQueryMonitorTopContributors_cli_topic"></a>

The following code example shows how to use start-query-monitor-top-contributors.

AWS CLI
To start a query
The following start-query-monitor-top-contributors example starts the query which returns a query ID to retrieve the top contributors.

```
aws networkflowmonitor start-query-monitor-top-contributors \
    --monitor-name {{Demo}} \
    --start-time {{2024-12-09T19:00:00Z}} \
    --end-time {{2024-12-09T19:15:00Z}} \
    --metric-name {{DATA_TRANSFERRED}} \
    --destination-category {{UNCLASSIFIED}}
```
Output:

```
{
    "queryId": "a1b2c3d4-5678-90ab-cdef-EXAMPLE11111"
}
```
For more information, see [Evaluate network flows with workload insights](https://docs.aws.amazon.com/AmazonCloudWatch/latest/monitoring/CloudWatch-NetworkFlowMonitor-configure-evaluate-flows.html) in the *Amazon CloudWatch User Guide*.
+  For API details, see [StartQueryMonitorTopContributors](https://awscli.amazonaws.com/v2/documentation/api/latest/reference/networkflowmonitor/start-query-monitor-top-contributors.html) in *AWS CLI Command Reference*.
