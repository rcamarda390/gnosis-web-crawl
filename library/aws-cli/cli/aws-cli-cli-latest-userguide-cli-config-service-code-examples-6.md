---
title: "AWS Config examples using AWS CLI: get-compliance-details-by-resource"
category: cli
audience: agent
tags: ["aws-cli"]
source_url: https://docs.aws.amazon.com/cli/latest/userguide/cli_config-service_code_examples.md
last_reviewed: 2026-11-25
verified_against: "AWS CLI v2 user guide snapshot 2026-11-25"
task: "Use AWS Config examples using AWS CLI: get-compliance-details-by-resource."
relates_to:
  - by-subject/aws-cli/cli/aws-cli-cli-latest-userguide-cli-config-service-code-examples.md
  - by-subject/aws-cli/cli/aws-cli-cli-latest-userguide-cli-config-service-code-examples-5.md
  - by-subject/aws-cli/cli/aws-cli-cli-latest-userguide-cli-config-service-code-examples-7.md
---

# AWS Config examples using AWS CLI

> Source: https://docs.aws.amazon.com/cli/latest/userguide/cli_config-service_code_examples.md · Verified against: AWS CLI v2 user guide snapshot 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use AWS Config examples using AWS CLI: get-compliance-details-by-resource.

## get-compliance-details-by-resource

<a name="config-service_GetComplianceDetailsByResource_cli_topic"></a>

The following code example shows how to use get-compliance-details-by-resource.

AWS CLI
To get the evaluation results for an AWS resource
The following get-compliance-details-by-resource example returns the evaluation results for each rule with which the EC2 instance i-1a2b3c4d does not comply.

```
aws configservice get-compliance-details-by-resource \
    --resource-type {{AWS::EC2::Instance}} \
    --resource-id {{i-1a2b3c4d}} \
    --compliance-types {{NON_COMPLIANT}}
```
Output:

## get-compliance-details-by-resource (cont. 1)

```
{
    "EvaluationResults": [
        {
            "EvaluationResultIdentifier": {
                "OrderingTimestamp": 1450314635.065,
                "EvaluationResultQualifier": {
                    "ResourceType": "AWS::EC2::Instance",
                    "ResourceId": "i-1a2b3c4d",
                    "ConfigRuleName": "InstanceTypesAreT2micro"
                }
            },
            "ResultRecordedTime": 1450314643.288,
            "ConfigRuleInvokedTime": 1450314643.034,
            "ComplianceType": "NON_COMPLIANT"
        },
        {
            "EvaluationResultIdentifier": {
                "OrderingTimestamp": 1450314635.065,
                "EvaluationResultQualifier": {
                    "ResourceType": "AWS::EC2::Instance",
                    "ResourceId": "i-1a2b3c4d",
                    "ConfigRuleName": "RequiredTagForEC2Instances"
                }
            },
            "ResultRecordedTime": 1450314645.261,
            "ConfigRuleInvokedTime": 1450314642.948,
            "ComplianceType": "NON_COMPLIANT"
        }
    ]
}
```
For more information, see [Viewing Compliance Information and Evaluation Results for your AWS Resources with AWS Config](https://docs.aws.amazon.com/config/latest/developerguide/evaluate-config_view-compliance.html) in the *AWS Config Developer Guide*.
+  For API details, see [GetComplianceDetailsByResource](https://awscli.amazonaws.com/v2/documentation/api/latest/reference/configservice/get-compliance-details-by-resource.html) in *AWS CLI Command Reference*.

## get-compliance-summary-by-config-rule

<a name="config-service_GetComplianceSummaryByConfigRule_cli_topic"></a>

The following code example shows how to use get-compliance-summary-by-config-rule.

AWS CLI
To get the compliance summary for your AWS Config rules
The following get-compliance-summary-by-config-rule example returns the number of rules that are compliant and the number that are noncompliant.

```
aws configservice get-compliance-summary-by-config-rule
```
In the output, the value for each CappedCount attribute indicates how many rules are compliant or noncompliant.
Output:

```
{
    "ComplianceSummary": {
        "NonCompliantResourceCount": {
            "CappedCount": 3,
            "CapExceeded": false
        },
        "ComplianceSummaryTimestamp": 1452204131.493,
        "CompliantResourceCount": {
            "CappedCount": 2,
            "CapExceeded": false
        }
    }
}
```
For more information, see [Viewing Compliance Information and Evaluation Results for your AWS Resources with AWS Config](https://docs.aws.amazon.com/config/latest/developerguide/evaluate-config_view-compliance.html) in the *AWS Config Developer Guide*.
+  For API details, see [GetComplianceSummaryByConfigRule](https://awscli.amazonaws.com/v2/documentation/api/latest/reference/configservice/get-compliance-summary-by-config-rule.html) in *AWS CLI Command Reference*.
