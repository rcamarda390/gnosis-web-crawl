---
title: "Network Flow Monitor examples using AWS CLI: get-query-results-workload-insights-top-contributors"
category: cli
audience: agent
tags: ["aws-cli"]
source_url: https://docs.aws.amazon.com/cli/latest/userguide/cli_networkflowmonitor_code_examples.md
last_reviewed: 2026-11-25
verified_against: "AWS CLI v2 user guide snapshot 2026-11-25"
task: "Use Network Flow Monitor examples using AWS CLI: get-query-results-workload-insights-top-contributors."
relates_to:
  - by-subject/aws-cli/cli/aws-cli-cli-latest-userguide-cli-networkflowmonitor-code-examples.md
  - by-subject/aws-cli/cli/aws-cli-cli-latest-userguide-cli-networkflowmonitor-code-examples-2.md
  - by-subject/aws-cli/cli/aws-cli-cli-latest-userguide-cli-networkflowmonitor-code-examples-4.md
---

# Network Flow Monitor examples using AWS CLI

> Source: https://docs.aws.amazon.com/cli/latest/userguide/cli_networkflowmonitor_code_examples.md · Verified against: AWS CLI v2 user guide snapshot 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use Network Flow Monitor examples using AWS CLI: get-query-results-workload-insights-top-contributors.

## get-query-results-workload-insights-top-contributors

<a name="networkflowmonitor_GetQueryResultsWorkloadInsightsTopContributors_cli_topic"></a>

The following code example shows how to use get-query-results-workload-insights-top-contributors.

AWS CLI
To retrieve the top contributors on workload insights
The following get-query-results-workload-insights-top-contributors example returns the data for the specified query.

```
aws networkflowmonitor get-query-results-workload-insights-top-contributors \
    --scope-id {{a1b2c3d4-5678-90ab-cdef-EXAMPLE11111}} \
    --query-id {{a1b2c3d4-5678-90ab-cdef-EXAMPLE22222}}
```
Output:

```
{
    "topContributors": [
        {
            "accountId": "123456789012",
            "localSubnetId": "subnet-0a5b30fb95dca2c14",
            "localAz": "use1-az6",
            "localVpcId": "vpc-03ea55eeda25adbb0",
            "localRegion": "us-west-2",
            "remoteIdentifier": "",
            "value": 908443,
            "localSubnetArn": "arn:aws:ec2:us-west-2:123456789012:subnet/subnet-0a5b30fb95dca2c14",
            "localVpcArn": "arn:aws:ec2:us-west-2:123456789012:vpc/vpc-03ea55eeda25adbb0"
        }
    ]
}
```
For more information, see [Evaluate network flows with workload insights](https://docs.aws.amazon.com/AmazonCloudWatch/latest/monitoring/CloudWatch-NetworkFlowMonitor-configure-evaluate-flows.html) in the *Amazon CloudWatch User Guide*.
+  For API details, see [GetQueryResultsWorkloadInsightsTopContributors](https://awscli.amazonaws.com/v2/documentation/api/latest/reference/networkflowmonitor/get-query-results-workload-insights-top-contributors.html) in *AWS CLI Command Reference*.

## get-query-status-monitor-top-contributors

<a name="networkflowmonitor_GetQueryStatusMonitorTopContributors_cli_topic"></a>

The following code example shows how to use get-query-status-monitor-top-contributors.

AWS CLI
To retrieve the status of the query
The following get-query-status-monitor-top-contributors example displays the current status of the query in the specified account.

```
aws networkflowmonitor get-query-status-monitor-top-contributors \
    --monitor-name {{Demo}} \
    --query-id {{a1b2c3d4-5678-90ab-cdef-EXAMPLE11111}}
```
Output:

```
{
    "status": "SUCCEEDED"
}
```
For more information, see [Evaluate network flows with workload insights](https://docs.aws.amazon.com/AmazonCloudWatch/latest/monitoring/CloudWatch-NetworkFlowMonitor-configure-evaluate-flows.html) in the *Amazon CloudWatch User Guide*.
+  For API details, see [GetQueryStatusMonitorTopContributors](https://awscli.amazonaws.com/v2/documentation/api/latest/reference/networkflowmonitor/get-query-status-monitor-top-contributors.html) in *AWS CLI Command Reference*.

## get-query-status-workload-insights-top-contributors-data

<a name="networkflowmonitor_GetQueryStatusWorkloadInsightsTopContributorsData_cli_topic"></a>

The following code example shows how to use get-query-status-workload-insights-top-contributors-data.

AWS CLI
To retrieve the status of the query
The following get-query-status-workload-insights-top-contributors-data example displays the current status of the query in the specified account.

```
aws networkflowmonitor get-query-status-workload-insights-top-contributors-data \
    --scope-id {{a1b2c3d4-5678-90ab-cdef-EXAMPLE11111}} \
    --query-id {{a1b2c3d4-5678-90ab-cdef-EXAMPLE22222}}
```
Output:

```
{
    "status": "SUCCEEDED"
}
```
For more information, see [Evaluate network flows with workload insights](https://docs.aws.amazon.com/AmazonCloudWatch/latest/monitoring/CloudWatch-NetworkFlowMonitor-configure-evaluate-flows.html) in the *Amazon CloudWatch User Guide*.
+  For API details, see [GetQueryStatusWorkloadInsightsTopContributorsData](https://awscli.amazonaws.com/v2/documentation/api/latest/reference/networkflowmonitor/get-query-status-workload-insights-top-contributors-data.html) in *AWS CLI Command Reference*.
