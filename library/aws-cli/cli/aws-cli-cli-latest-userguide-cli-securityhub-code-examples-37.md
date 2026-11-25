---
title: "Security Hub CSPM examples using AWS CLI: update-finding-aggregator"
category: cli
audience: agent
tags: ["aws-cli"]
source_url: https://docs.aws.amazon.com/cli/latest/userguide/cli_securityhub_code_examples.md
last_reviewed: 2026-11-25
verified_against: "AWS CLI v2 user guide snapshot 2026-11-25"
task: "Use Security Hub CSPM examples using AWS CLI: update-finding-aggregator."
relates_to:
  - by-subject/aws-cli/cli/aws-cli-cli-latest-userguide-cli-securityhub-code-examples.md
  - by-subject/aws-cli/cli/aws-cli-cli-latest-userguide-cli-securityhub-code-examples-36.md
  - by-subject/aws-cli/cli/aws-cli-cli-latest-userguide-cli-securityhub-code-examples-38.md
---

# Security Hub CSPM examples using AWS CLI

> Source: https://docs.aws.amazon.com/cli/latest/userguide/cli_securityhub_code_examples.md · Verified against: AWS CLI v2 user guide snapshot 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use Security Hub CSPM examples using AWS CLI: update-finding-aggregator.

## update-finding-aggregator

<a name="securityhub_UpdateFindingAggregator_cli_topic"></a>

The following code example shows how to use update-finding-aggregator.

AWS CLI
To update the current finding aggregation configuration
The following update-finding-aggregator example changes the finding aggregation configuration to link from selected Regions. It is run from US East (Virginia), which is the aggregation Region. It selects US West (N. California) and US West (Oregon) as the linked Regions.

```
aws securityhub update-finding-aggregator \
    --region {{us-east-1}} \
    --finding-aggregator-arn {{arn:aws:securityhub:us-east-1:123456789012:finding-aggregator/a1b2c3d4-5678-90ab-cdef-EXAMPLE11111}} \
    --region-linking-mode {{SPECIFIED_REGIONS}} \
    --regions {{us-west-1,us-west-2}}
```
This command produces no output.
For more information, see [Updating the finding aggregation configuration](https://docs.aws.amazon.com/securityhub/latest/userguide/finding-aggregation-update.html) in the *AWS Security Hub User Guide*.
+  For API details, see [UpdateFindingAggregator](https://awscli.amazonaws.com/v2/documentation/api/latest/reference/securityhub/update-finding-aggregator.html) in *AWS CLI Command Reference*.

## update-insight

<a name="securityhub_UpdateInsight_cli_topic"></a>

The following code example shows how to use update-insight.

AWS CLI
Example 1: To change the filter for a custom insight
The following update-insight example changes the filters for a custom insight. The updated insight looks for findings with a high severity that are related to AWS roles.

```
aws securityhub update-insight \
    --insight-arn {{"arn:aws:securityhub:us-west-2:123456789012:insight/123456789012/custom/a1b2c3d4-5678-90ab-cdef-EXAMPLE11111"}} \
    --filters '{{{"ResourceType": [{ "Comparison": "EQUALS", "Value": "AwsIamRole"}], "SeverityLabel": [{"Comparison": "EQUALS", "Value": "HIGH"}]}}}' \
    --name {{"High severity role findings"}}
```
This command produces no output.
Example 2: To change the grouping attribute for a custom insight
The following update-insight example changes the grouping attribute for the custom insight with the specified ARN. The new grouping attribute is the resource ID.

```
aws securityhub update-insight \
    --insight-arn {{"arn:aws:securityhub:us-west-2:123456789012:insight/123456789012/custom/a1b2c3d4-5678-90ab-cdef-EXAMPLE11111"}} \
    --group-by-attribute {{"ResourceId"}} \
    --name {{"Critical role findings"}}
```
This command produces no output.
For more information, see [Managing custom insights](https://docs.aws.amazon.com/securityhub/latest/userguide/securityhub-custom-insights.html) in the *AWS Security Hub User Guide*.
+  For API details, see [UpdateInsight](https://awscli.amazonaws.com/v2/documentation/api/latest/reference/securityhub/update-insight.html) in *AWS CLI Command Reference*.
