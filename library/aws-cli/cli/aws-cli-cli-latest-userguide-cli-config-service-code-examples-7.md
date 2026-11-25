---
title: "AWS Config examples using AWS CLI: get-compliance-summary-by-resource-type"
category: cli
audience: agent
tags: ["aws-cli"]
source_url: https://docs.aws.amazon.com/cli/latest/userguide/cli_config-service_code_examples.md
last_reviewed: 2026-11-25
verified_against: "AWS CLI v2 user guide snapshot 2026-11-25"
task: "Use AWS Config examples using AWS CLI: get-compliance-summary-by-resource-type."
relates_to:
  - by-subject/aws-cli/cli/aws-cli-cli-latest-userguide-cli-config-service-code-examples.md
  - by-subject/aws-cli/cli/aws-cli-cli-latest-userguide-cli-config-service-code-examples-6.md
  - by-subject/aws-cli/cli/aws-cli-cli-latest-userguide-cli-config-service-code-examples-8.md
---

# AWS Config examples using AWS CLI

> Source: https://docs.aws.amazon.com/cli/latest/userguide/cli_config-service_code_examples.md · Verified against: AWS CLI v2 user guide snapshot 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use AWS Config examples using AWS CLI: get-compliance-summary-by-resource-type.

## get-compliance-summary-by-resource-type

<a name="config-service_GetComplianceSummaryByResourceType_cli_topic"></a>

The following code example shows how to use get-compliance-summary-by-resource-type.

AWS CLI
Example 1: To get the compliance summary for all resource types
The following get-compliance-summary-by-resource-type example returns the number of AWS resources that are noncompliant and the number that are compliant.

```
aws configservice get-compliance-summary-by-resource-type
```
In the output, the value for each CappedCount attribute indicates how many resources are compliant or noncompliant.
Output:

```
{
    "ComplianceSummariesByResourceType": [
        {
            "ComplianceSummary": {
                "NonCompliantResourceCount": {
                    "CappedCount": 16,
                    "CapExceeded": false
                },
                "ComplianceSummaryTimestamp": 1453237464.543,
                "CompliantResourceCount": {
                    "CappedCount": 10,
                    "CapExceeded": false
                }
            }
        }
    ]
}
```
For more information, see [Viewing Compliance Information and Evaluation Results for your AWS Resources with AWS Config](https://docs.aws.amazon.com/config/latest/developerguide/evaluate-config_view-compliance.html) in the *AWS Config Developer Guide*.
Example 2: To get the compliance summary for a specific resource type
The following get-compliance-summary-by-resource-type example returns the number of EC2 instances that are noncompliant and the number that are compliant.

```
aws configservice get-compliance-summary-by-resource-type \
    --resource-types {{AWS::EC2::Instance}}
```
In the output, the value for each CappedCount attribute indicates how many resources are compliant or noncompliant.
Output:

## get-compliance-summary-by-resource-type (cont. 1)

```
{
    "ComplianceSummariesByResourceType": [
        {
            "ResourceType": "AWS::EC2::Instance",
            "ComplianceSummary": {
                "NonCompliantResourceCount": {
                    "CappedCount": 3,
                    "CapExceeded": false
                },
                "ComplianceSummaryTimestamp": 1452204923.518,
                "CompliantResourceCount": {
                    "CappedCount": 7,
                    "CapExceeded": false
                }
            }
        }
    ]
}
```
For more information, see [Viewing Compliance Information and Evaluation Results for your AWS Resources with AWS Config](https://docs.aws.amazon.com/config/latest/developerguide/evaluate-config_view-compliance.html) in the *AWS Config Developer Guide*.
+  For API details, see [GetComplianceSummaryByResourceType](https://awscli.amazonaws.com/v2/documentation/api/latest/reference/configservice/get-compliance-summary-by-resource-type.html) in *AWS CLI Command Reference*.

## get-resource-config-history

<a name="config-service_GetResourceConfigHistory_cli_topic"></a>

The following code example shows how to use get-resource-config-history.

AWS CLI
To get the configuration history of an AWS resource
The following get-resource-config-history example returns a list of configuration items for an EC2 instance with an ID of i-1a2b3c4d.

```
aws configservice get-resource-config-history \
    --resource-type {{AWS::EC2::Instance}} \
    --resource-id {{i-1a2b3c4d}}
```
Output:
