---
title: "X-Ray examples using AWS CLI: get-sampling-targets"
category: cli
audience: agent
tags: ["aws-cli"]
source_url: https://docs.aws.amazon.com/cli/latest/userguide/cli_xray_code_examples.md
last_reviewed: 2026-11-25
verified_against: "AWS CLI v2 user guide snapshot 2026-11-25"
task: "Use X-Ray examples using AWS CLI: get-sampling-targets."
relates_to:
  - by-subject/aws-cli/cli/aws-cli-cli-latest-userguide-cli-xray-code-examples.md
  - by-subject/aws-cli/cli/aws-cli-cli-latest-userguide-cli-xray-code-examples-4.md
  - by-subject/aws-cli/cli/aws-cli-cli-latest-userguide-cli-xray-code-examples-6.md
---

# X-Ray examples using AWS CLI

> Source: https://docs.aws.amazon.com/cli/latest/userguide/cli_xray_code_examples.md · Verified against: AWS CLI v2 user guide snapshot 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use X-Ray examples using AWS CLI: get-sampling-targets.

## get-sampling-targets

<a name="xray_GetSamplingTargets_cli_topic"></a>

The following code example shows how to use get-sampling-targets.

AWS CLI
To request a sampling quota
The following get-sampling-targets example requests a sampling quota for rules that the service is using to sample requests. The response from AWS X-Ray includes a quota that can be used instead of borrowing from the reservoir.

```
aws xray get-sampling-targets \
    --sampling-statistics-documents '{{[ { "RuleName": "base-scorekeep", "ClientID": "ABCDEF1234567890ABCDEF10", "Timestamp": "2018-07-07T00:20:06", "RequestCount": 110, "SampledCount": 20, "BorrowCount": 10 }, { "RuleName": "polling-scorekeep", "ClientID": "ABCDEF1234567890ABCDEF10", "Timestamp": "2018-07-07T00:20:06", "RequestCount": 31, "SampledCount": 0, "BorrowCount": 0 } ]}}'
```
Output:

```
{
    "SamplingTargetDocuments": [
        {
            "RuleName": "base-scorekeep",
            "FixedRate": 0.1,
            "ReservoirQuota": 2,
            "ReservoirQuotaTTL": 1530923107.0,
            "Interval": 10
        },
        {
            "RuleName": "polling-scorekeep",
            "FixedRate": 0.003,
            "ReservoirQuota": 0,
            "ReservoirQuotaTTL": 1530923107.0,
            "Interval": 10
        }
    ],
    "LastRuleModification": 1530920505.0,
    "UnprocessedStatistics": []
}
```
For more information, see [Using Sampling Rules with the X-Ray API](https://docs.aws.amazon.com/en_pv/xray/latest/devguide/xray-api-sampling.html) in the *AWS X-Ray Developer Guide*.
+  For API details, see [GetSamplingTargets](https://awscli.amazonaws.com/v2/documentation/api/latest/reference/xray/get-sampling-targets.html) in *AWS CLI Command Reference*.

## get-service-graph

<a name="xray_GetServiceGraph_cli_topic"></a>

The following code example shows how to use get-service-graph.

AWS CLI
To get a service graph
The following get-service-graph example displays a document within a specified time period that describes services processing incoming requests, and the downstream services that they call as a result.

```
aws xray get-service-graph \
    --start-time {{1568835392.0}} \
    --end-time {{1568835446.0}}
```
Output:
