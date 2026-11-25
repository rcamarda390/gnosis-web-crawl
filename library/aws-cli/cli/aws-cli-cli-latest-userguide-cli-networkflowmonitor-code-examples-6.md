---
title: "Network Flow Monitor examples using AWS CLI: start-query-workload-insights-top-contributors-data"
category: cli
audience: agent
tags: ["aws-cli"]
source_url: https://docs.aws.amazon.com/cli/latest/userguide/cli_networkflowmonitor_code_examples.md
last_reviewed: 2026-11-25
verified_against: "AWS CLI v2 user guide snapshot 2026-11-25"
task: "Use Network Flow Monitor examples using AWS CLI: start-query-workload-insights-top-contributors-data."
relates_to:
  - by-subject/aws-cli/cli/aws-cli-cli-latest-userguide-cli-networkflowmonitor-code-examples.md
  - by-subject/aws-cli/cli/aws-cli-cli-latest-userguide-cli-networkflowmonitor-code-examples-5.md
  - by-subject/aws-cli/cli/aws-cli-cli-latest-userguide-cli-networkflowmonitor-code-examples-7.md
---

# Network Flow Monitor examples using AWS CLI

> Source: https://docs.aws.amazon.com/cli/latest/userguide/cli_networkflowmonitor_code_examples.md · Verified against: AWS CLI v2 user guide snapshot 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use Network Flow Monitor examples using AWS CLI: start-query-workload-insights-top-contributors-data.

## start-query-workload-insights-top-contributors-data

<a name="networkflowmonitor_StartQueryWorkloadInsightsTopContributorsData_cli_topic"></a>

The following code example shows how to use start-query-workload-insights-top-contributors-data.

AWS CLI
To start a query
The following start-query-workload-insights-top-contributors-data example starts the query which returns a query ID to retrieve the top contributors.

```
aws networkflowmonitor start-query-workload-insights-top-contributors-data \
    --scope-id {{a1b2c3d4-5678-90ab-cdef-EXAMPLE11111}} \
    --start-time {{2024-12-09T19:00:00Z}} \
    --end-time {{2024-12-09T19:15:00Z}} \
    --metric-name {{DATA_TRANSFERRED}} \
    --destination-category {{UNCLASSIFIED}}
```
Output:

```
{
    "queryId": "a1b2c3d4-5678-90ab-cdef-EXAMPLE22222"
}
```
For more information, see [Evaluate network flows with workload insights](https://docs.aws.amazon.com/AmazonCloudWatch/latest/monitoring/CloudWatch-NetworkFlowMonitor-configure-evaluate-flows.html) in the *Amazon CloudWatch User Guide*.
+  For API details, see [StartQueryWorkloadInsightsTopContributorsData](https://awscli.amazonaws.com/v2/documentation/api/latest/reference/networkflowmonitor/start-query-workload-insights-top-contributors-data.html) in *AWS CLI Command Reference*.

## start-query-workload-insights-top-contributors

<a name="networkflowmonitor_StartQueryWorkloadInsightsTopContributors_cli_topic"></a>

The following code example shows how to use start-query-workload-insights-top-contributors.

AWS CLI
To start a query
The following start-query-workload-insights-top-contributors example starts the query which returns a query ID to retrieve the top contributors.

```
aws networkflowmonitor start-query-workload-insights-top-contributors \
    --scope-id {{a1b2c3d4-5678-90ab-cdef-EXAMPLE11111}} \
    --start-time {{2024-12-09T19:00:00Z}} \
    --end-time {{2024-12-09T19:15:00Z}} \
    --metric-name {{DATA_TRANSFERRED}} \
    --destination-category {{UNCLASSIFIED}}
```
Output:

```
{
    "queryId": "a1b2c3d4-5678-90ab-cdef-EXAMPLE22222"
}
```
For more information, see [Evaluate network flows with workload insights](https://docs.aws.amazon.com/AmazonCloudWatch/latest/monitoring/CloudWatch-NetworkFlowMonitor-configure-evaluate-flows.html) in the *Amazon CloudWatch User Guide*.
+  For API details, see [StartQueryWorkloadInsightsTopContributors](https://awscli.amazonaws.com/v2/documentation/api/latest/reference/networkflowmonitor/start-query-workload-insights-top-contributors.html) in *AWS CLI Command Reference*.

## stop-query-monitor-top-contributors

<a name="networkflowmonitor_StopQueryMonitorTopContributors_cli_topic"></a>

The following code example shows how to use stop-query-monitor-top-contributors.

AWS CLI
To stop a query
The following stop-query-monitor-top-contributors example stops the query in the specified account.

```
aws networkflowmonitor stop-query-monitor-top-contributors \
    --monitor-name {{Demo}} \
    --query-id {{a1b2c3d4-5678-90ab-cdef-EXAMPLE11111}}
```
This command produces no output.
For more information, see [Evaluate network flows with workload insights](https://docs.aws.amazon.com/AmazonCloudWatch/latest/monitoring/CloudWatch-NetworkFlowMonitor-configure-evaluate-flows.html) in the *Amazon CloudWatch User Guide*.
+  For API details, see [StopQueryMonitorTopContributors](https://awscli.amazonaws.com/v2/documentation/api/latest/reference/networkflowmonitor/stop-query-monitor-top-contributors.html) in *AWS CLI Command Reference*.
