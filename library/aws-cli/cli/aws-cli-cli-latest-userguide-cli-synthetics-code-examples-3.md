---
title: "CloudWatch Synthetics examples using AWS CLI: describe-canaries"
category: cli
audience: agent
tags: ["aws-cli"]
source_url: https://docs.aws.amazon.com/cli/latest/userguide/cli_synthetics_code_examples.md
last_reviewed: 2026-11-25
verified_against: "AWS CLI v2 user guide snapshot 2026-11-25"
task: "Use CloudWatch Synthetics examples using AWS CLI: describe-canaries."
relates_to:
  - by-subject/aws-cli/cli/aws-cli-cli-latest-userguide-cli-synthetics-code-examples.md
  - by-subject/aws-cli/cli/aws-cli-cli-latest-userguide-cli-synthetics-code-examples-2.md
  - by-subject/aws-cli/cli/aws-cli-cli-latest-userguide-cli-synthetics-code-examples-4.md
---

# CloudWatch Synthetics examples using AWS CLI

> Source: https://docs.aws.amazon.com/cli/latest/userguide/cli_synthetics_code_examples.md · Verified against: AWS CLI v2 user guide snapshot 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use CloudWatch Synthetics examples using AWS CLI: describe-canaries.

## describe-canaries

<a name="synthetics_DescribeCanaries_cli_topic"></a>

The following code example shows how to use describe-canaries.

AWS CLI
To list canaries in your account
The following describe-canaries example lists the details of canaries in your account.

```
aws synthetics describe-canaries
```
Output:

## describe-canaries (cont. 1)

```
{
    "Canaries": [
        {
            "Id": "a1b2c3d4-5678-90ab-cdef-EXAMPLE11111",
            "Name": "demo_canary",
            "Code": {
                "SourceLocationArn": "arn:aws:lambda:us-west-2:123456789012:layer:cwsyn-demo_canary-a1b2c3d4-5678-90ab-cdef-example11111b8:1",
                "Handler": "pageLoadBlueprint.handler"
            },
            "ExecutionRoleArn": "arn:aws:iam::123456789012:role/service-role/CloudWatchSyntheticsRole-demo_canary-a12-a123bc456789",
            "Schedule": {
                "Expression": "rate(5 minutes)",
                "DurationInSeconds": 0
            },
            "RunConfig": {
                "TimeoutInSeconds": 300,
                "MemoryInMB": 1000,
                "ActiveTracing": false
            },
            "SuccessRetentionPeriodInDays": 31,
            "FailureRetentionPeriodInDays": 31,
            "Status": {
            "State": "RUNNING"
            },
            "Timeline": {
                "Created": "2024-10-15T18:55:15.168000+05:30",
                "LastModified": "2024-10-15T18:55:40.540000+05:30",
                "LastStarted": "2024-10-15T18:55:40.540000+05:30"
            },
            "ArtifactS3Location": "cw-syn-results-123456789012-us-west-2/canary/us-west-2/demo_canary-a12-a123bc456789",
            "EngineArn": "arn:aws:lambda:us-west-2:123456789012:function:cwsyn-demo_canary-a1b2c3d4-5678-90ab-cdef-example111118:1",
            "RuntimeVersion": "syn-nodejs-puppeteer-9.1",
            "Tags": {
                "blueprint": "heartbeat"
            }
        }
    ]
}
```
For more information, see [Synthetic monitoring (canaries)](https://docs.aws.amazon.com/AmazonCloudWatch/latest/monitoring/CloudWatch_Synthetics_Canaries.html) in the *Amazon CloudWatch User Guide*.
+  For API details, see [DescribeCanaries](https://awscli.amazonaws.com/v2/documentation/api/latest/reference/synthetics/describe-canaries.html) in *AWS CLI Command Reference*.

## describe-runtime-versions

<a name="synthetics_DescribeRuntimeVersions_cli_topic"></a>

The following code example shows how to use describe-runtime-versions.

AWS CLI
To return a list of synthetics canary runtime versions
The following describe-runtime-versions example returns the list of synthetics canary runtime versions.

```
aws synthetics describe-runtime-versions
```
Output:
