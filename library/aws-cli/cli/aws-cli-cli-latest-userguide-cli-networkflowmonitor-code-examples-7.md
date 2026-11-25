---
title: "Network Flow Monitor examples using AWS CLI: stop-query-workload-insights-top-contributors-data"
category: cli
audience: agent
tags: ["aws-cli"]
source_url: https://docs.aws.amazon.com/cli/latest/userguide/cli_networkflowmonitor_code_examples.md
last_reviewed: 2026-11-25
verified_against: "AWS CLI v2 user guide snapshot 2026-11-25"
task: "Use Network Flow Monitor examples using AWS CLI: stop-query-workload-insights-top-contributors-data."
relates_to:
  - by-subject/aws-cli/cli/aws-cli-cli-latest-userguide-cli-networkflowmonitor-code-examples.md
  - by-subject/aws-cli/cli/aws-cli-cli-latest-userguide-cli-networkflowmonitor-code-examples-6.md
  - by-subject/aws-cli/cli/aws-cli-cli-latest-userguide-cli-networkflowmonitor-code-examples-8.md
---

# Network Flow Monitor examples using AWS CLI

> Source: https://docs.aws.amazon.com/cli/latest/userguide/cli_networkflowmonitor_code_examples.md · Verified against: AWS CLI v2 user guide snapshot 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use Network Flow Monitor examples using AWS CLI: stop-query-workload-insights-top-contributors-data.

## stop-query-workload-insights-top-contributors-data

<a name="networkflowmonitor_StopQueryWorkloadInsightsTopContributorsData_cli_topic"></a>

The following code example shows how to use stop-query-workload-insights-top-contributors-data.

AWS CLI
To stop a query
The following stop-query-workload-insights-top-contributors-data example stops the query in the specified account.

```
aws networkflowmonitor stop-query-workload-insights-top-contributors-data \
    --scope-id {{a1b2c3d4-5678-90ab-cdef-EXAMPLE11111}} \
    --query-id {{a1b2c3d4-5678-90ab-cdef-EXAMPLE22222}}
```
This command produces no output.
For more information, see [Evaluate network flows with workload insights](https://docs.aws.amazon.com/AmazonCloudWatch/latest/monitoring/CloudWatch-NetworkFlowMonitor-configure-evaluate-flows.html) in the *Amazon CloudWatch User Guide*.
+  For API details, see [StopQueryWorkloadInsightsTopContributorsData](https://awscli.amazonaws.com/v2/documentation/api/latest/reference/networkflowmonitor/stop-query-workload-insights-top-contributors-data.html) in *AWS CLI Command Reference*.

## stop-query-workload-insights-top-contributors

<a name="networkflowmonitor_StopQueryWorkloadInsightsTopContributors_cli_topic"></a>

The following code example shows how to use stop-query-workload-insights-top-contributors.

AWS CLI
To stop a query
The following stop-query-workload-insights-top-contributors example stops the query in the specified account.

```
aws networkflowmonitor stop-query-workload-insights-top-contributors \
    --scope-id {{a1b2c3d4-5678-90ab-cdef-EXAMPLE11111}} \
    --query-id {{a1b2c3d4-5678-90ab-cdef-EXAMPLE22222}}
```
This command produces no output.
For more information, see [Evaluate network flows with workload insights](https://docs.aws.amazon.com/AmazonCloudWatch/latest/monitoring/CloudWatch-NetworkFlowMonitor-configure-evaluate-flows.html) in the *Amazon CloudWatch User Guide*.
+  For API details, see [StopQueryWorkloadInsightsTopContributors](https://awscli.amazonaws.com/v2/documentation/api/latest/reference/networkflowmonitor/stop-query-workload-insights-top-contributors.html) in *AWS CLI Command Reference*.

## tag-resource

<a name="networkflowmonitor_TagResource_cli_topic"></a>

The following code example shows how to use tag-resource.

AWS CLI
To add a tag to the specified resource
The following tag-resource example adds a tag to the monitor in the specified account.

```
aws networkflowmonitor tag-resource \
    --resource-arn {{arn:aws:networkflowmonitor:us-west-2:123456789012:monitor/Demo}} \
    --tags {{Key=stack,Value=Production}}
```
This command produces no output.
For more information, see [Tagging your Amazon CloudWatch resources](https://docs.aws.amazon.com/AmazonCloudWatch/latest/monitoring/CloudWatch-Tagging.html) in the *Amazon CloudWatch User Guide*.
+  For API details, see [TagResource](https://awscli.amazonaws.com/v2/documentation/api/latest/reference/networkflowmonitor/tag-resource.html) in *AWS CLI Command Reference*.

## untag-resource

<a name="networkflowmonitor_UntagResource_cli_topic"></a>

The following code example shows how to use untag-resource.

AWS CLI
To remove a tag from the specified resource
The following untag-resource example removes a tag from the monitor in the specified account.

```
aws networkflowmonitor untag-resource \
    --resource-arn {{arn:aws:networkflowmonitor:us-west-2:123456789012:monitor/Demo}} \
    --tag-keys {{stack}}
```
This command produces no output.
For more information, see [Tagging your Amazon CloudWatch resources](https://docs.aws.amazon.com/AmazonCloudWatch/latest/monitoring/CloudWatch-Tagging.html) in the *Amazon CloudWatch User Guide*.
+  For API details, see [UntagResource](https://awscli.amazonaws.com/v2/documentation/api/latest/reference/networkflowmonitor/untag-resource.html) in *AWS CLI Command Reference*.
