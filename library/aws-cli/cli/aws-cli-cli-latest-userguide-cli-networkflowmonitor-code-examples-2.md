---
title: "Network Flow Monitor examples using AWS CLI: delete-scope"
category: cli
audience: agent
tags: ["aws-cli"]
source_url: https://docs.aws.amazon.com/cli/latest/userguide/cli_networkflowmonitor_code_examples.md
last_reviewed: 2026-11-25
verified_against: "AWS CLI v2 user guide snapshot 2026-11-25"
task: "Use Network Flow Monitor examples using AWS CLI: delete-scope."
relates_to:
  - by-subject/aws-cli/cli/aws-cli-cli-latest-userguide-cli-networkflowmonitor-code-examples.md
  - by-subject/aws-cli/cli/aws-cli-cli-latest-userguide-cli-networkflowmonitor-code-examples-3.md
---

# Network Flow Monitor examples using AWS CLI

> Source: https://docs.aws.amazon.com/cli/latest/userguide/cli_networkflowmonitor_code_examples.md · Verified against: AWS CLI v2 user guide snapshot 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use Network Flow Monitor examples using AWS CLI: delete-scope.

## delete-scope

<a name="networkflowmonitor_DeleteScope_cli_topic"></a>

The following code example shows how to use delete-scope.

AWS CLI
To delete a scope
The following delete-scope example deletes a specified scope.

```
aws networkflowmonitor delete-scope \
    --scope-id {{a1b2c3d4-5678-90ab-cdef-EXAMPLE11111}}
```
This command produces no output.
For more information, see [Components and features of Network Flow Monitor](https://docs.aws.amazon.com/AmazonCloudWatch/latest/monitoring/CloudWatch-NetworkFlowMonitor-components.html) in the *Amazon CloudWatch User Guide*.
+  For API details, see [DeleteScope](https://awscli.amazonaws.com/v2/documentation/api/latest/reference/networkflowmonitor/delete-scope.html) in *AWS CLI Command Reference*.

## get-monitor

<a name="networkflowmonitor_GetMonitor_cli_topic"></a>

The following code example shows how to use get-monitor.

AWS CLI
To retrieve information about a monitor
The following get-monitor example displays information about the monitor named demo in the specified account.

```
aws networkflowmonitor get-monitor \
    --monitor-name {{Demo}}
```
Output:

```
{
    "monitorArn": "arn:aws:networkflowmonitor:us-west-2:123456789012:monitor/Demo",
    "monitorName": "Demo",
    "monitorStatus": "ACTIVE",
    "localResources": [
        {
            "type": "AWS::EC2::VPC",
            "identifier": "arn:aws:ec2:us-west-2:123456789012:vpc/vpc-03ea55eeda25adbb0"
        }
    ],
    "remoteResources": [],
    "createdAt": "2024-12-09T12:21:51.616000-06:00",
    "modifiedAt": "2024-12-09T12:21:55.412000-06:00",
    "tags": {}
}
```
For more information, see [Components and features of Network Flow Monitor](https://docs.aws.amazon.com/AmazonCloudWatch/latest/monitoring/CloudWatch-NetworkFlowMonitor-components.html) in the *Amazon CloudWatch User Guide*.
+  For API details, see [GetMonitor](https://awscli.amazonaws.com/v2/documentation/api/latest/reference/networkflowmonitor/get-monitor.html) in *AWS CLI Command Reference*.

## get-query-results-workload-insights-top-contributors-data

<a name="networkflowmonitor_GetQueryResultsWorkloadInsightsTopContributorsData_cli_topic"></a>

The following code example shows how to use get-query-results-workload-insights-top-contributors-data.

AWS CLI
To retrieve the top contributor data on workload insights
The following get-query-results-workload-insights-top-contributors-data example returns the data for the specified query.

```
aws networkflowmonitor get-query-results-workload-insights-top-contributors-data \
    --scope-id {{a1b2c3d4-5678-90ab-cdef-EXAMPLE11111}} \
    --query-id {{a1b2c3d4-5678-90ab-cdef-EXAMPLE22222}}
```
Output:

```
{
    "datapoints": [
        {
            "timestamps": [
                "2024-12-09T19:00:00+00:00",
                "2024-12-09T19:05:00+00:00",
                "2024-12-09T19:10:00+00:00"
            ],
            "values": [
                259943.0,
                194856.0,
                216432.0
            ],
            "label": "use1-az6"
        }
    ],
    "unit": "Bytes"
}
```
For more information, see [Evaluate network flows with workload insights](https://docs.aws.amazon.com/AmazonCloudWatch/latest/monitoring/CloudWatch-NetworkFlowMonitor-configure-evaluate-flows.html) in the *Amazon CloudWatch User Guide*.
+  For API details, see [GetQueryResultsWorkloadInsightsTopContributorsData](https://awscli.amazonaws.com/v2/documentation/api/latest/reference/networkflowmonitor/get-query-results-workload-insights-top-contributors-data.html) in *AWS CLI Command Reference*.
