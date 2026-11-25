---
title: "Security Hub CSPM examples using AWS CLI: get-findings (cont. 4)"
category: cli
audience: agent
tags: ["aws-cli"]
source_url: https://docs.aws.amazon.com/cli/latest/userguide/cli_securityhub_code_examples.md
last_reviewed: 2026-11-25
verified_against: "AWS CLI v2 user guide snapshot 2026-11-25"
task: "Use Security Hub CSPM examples using AWS CLI: get-findings (cont. 4)."
relates_to:
  - by-subject/aws-cli/cli/aws-cli-cli-latest-userguide-cli-securityhub-code-examples.md
  - by-subject/aws-cli/cli/aws-cli-cli-latest-userguide-cli-securityhub-code-examples-24.md
  - by-subject/aws-cli/cli/aws-cli-cli-latest-userguide-cli-securityhub-code-examples-26.md
---

# Security Hub CSPM examples using AWS CLI

> Source: https://docs.aws.amazon.com/cli/latest/userguide/cli_securityhub_code_examples.md · Verified against: AWS CLI v2 user guide snapshot 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use Security Hub CSPM examples using AWS CLI: get-findings (cont. 4).

## get-findings (cont. 4)

For more information, see [Filtering findings in Security Hub CSPM](https://docs.aws.amazon.com/securityhub/latest/userguide/securityhub-findings-manage.html) in the *AWS Security Hub User Guide*.
+  For API details, see [GetFindings](https://awscli.amazonaws.com/v2/documentation/api/latest/reference/securityhub/get-findings.html) in *AWS CLI Command Reference*.

## get-insight-results

<a name="securityhub_GetInsightResults_cli_topic"></a>

The following code example shows how to use get-insight-results.

AWS CLI
To retrieve the results for an insight
The following get-insight-results example returns the list of insight results for the insight with the specified ARN.

```
aws securityhub get-insight-results \
    --insight-arn {{"arn:aws:securityhub:us-west-2:123456789012:insight/123456789012/custom/a1b2c3d4-5678-90ab-cdef-EXAMPLE11111"}}
```
Output:

```
{
    "InsightResults": {
        "GroupByAttribute": "ResourceId",
        "InsightArn": "arn:aws:securityhub:us-west-2:123456789012:insight/123456789012/custom/a1b2c3d4-5678-90ab-cdef-EXAMPLE11111",
        "ResultValues": [
            {
                "Count": 10,
                "GroupByAttributeValue": "AWS::::Account:123456789111"
            },
            {
                "Count": 3,
                "GroupByAttributeValue": "AWS::::Account:123456789222"
            }
        ]
    }
}
```
For more information, see [Viewing and taking action on insight results and findings](https://docs.aws.amazon.com/securityhub/latest/userguide/securityhub-insights-view-take-action.html) in the *AWS Security Hub User Guide*.
+  For API details, see [GetInsightResults](https://awscli.amazonaws.com/v2/documentation/api/latest/reference/securityhub/get-insight-results.html) in *AWS CLI Command Reference*.

## get-insights

<a name="securityhub_GetInsights_cli_topic"></a>

The following code example shows how to use get-insights.

AWS CLI
To retrieve details about an insight
The following get-insights example retrieves the configuration details for the insight with the specified ARN.

```
aws securityhub get-insights \
    --insight-arns {{"arn:aws:securityhub:us-west-2:123456789012:insight/123456789012/custom/a1b2c3d4-5678-90ab-cdef-EXAMPLE11111"}}
```
Output:

```
{
    "Insights": [
        {
            "Filters": {
                "ResourceType": [
                    {
                        "Comparison": "EQUALS",
                        "Value": "AwsIamRole"
                    }
                ],
                "SeverityLabel": [
                    {
                        "Comparison": "EQUALS",
                        "Value": "CRITICAL"
                    }
                ]
            },
            "GroupByAttribute": "ResourceId",
            "InsightArn": "arn:aws:securityhub:us-west-2:123456789012:insight/123456789012/custom/a1b2c3d4-5678-90ab-cdef-EXAMPLE11111",
            "Name": "Critical role findings"
        }
    ]
}
```
For more information, see [Insights in AWS Security Hub](https://docs.aws.amazon.com/securityhub/latest/userguide/securityhub-insights.html) in the *AWS Security Hub User Guide*.
+  For API details, see [GetInsights](https://awscli.amazonaws.com/v2/documentation/api/latest/reference/securityhub/get-insights.html) in *AWS CLI Command Reference*.

## get-invitations-count

<a name="securityhub_GetInvitationsCount_cli_topic"></a>

The following code example shows how to use get-invitations-count.

AWS CLI
To retrieve the number of invitations that were not accepted
The following get-invitations-count example retrieves the number of invitations that the requesting account declined or did not respond to.

```
aws securityhub get-invitations-count
```
Output:

```
{
    "InvitationsCount": 3
}
```
For more information, see [Managing administrator and member accounts](https://docs.aws.amazon.com/securityhub/latest/userguide/securityhub-accounts.html) in the *AWS Security Hub User Guide*.
+  For API details, see [GetInvitationsCount](https://awscli.amazonaws.com/v2/documentation/api/latest/reference/securityhub/get-invitations-count.html) in *AWS CLI Command Reference*.
