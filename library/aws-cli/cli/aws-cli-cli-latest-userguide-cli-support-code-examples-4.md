---
title: "Support examples using AWS CLI: describe-trusted-advisor-check-refresh-statuses"
category: cli
audience: agent
tags: ["aws-cli"]
source_url: https://docs.aws.amazon.com/cli/latest/userguide/cli_support_code_examples.md
last_reviewed: 2026-11-25
verified_against: "AWS CLI v2 user guide snapshot 2026-11-25"
task: "Use Support examples using AWS CLI: describe-trusted-advisor-check-refresh-statuses."
relates_to:
  - by-subject/aws-cli/cli/aws-cli-cli-latest-userguide-cli-support-code-examples.md
  - by-subject/aws-cli/cli/aws-cli-cli-latest-userguide-cli-support-code-examples-3.md
  - by-subject/aws-cli/cli/aws-cli-cli-latest-userguide-cli-support-code-examples-5.md
---

# Support examples using AWS CLI

> Source: https://docs.aws.amazon.com/cli/latest/userguide/cli_support_code_examples.md · Verified against: AWS CLI v2 user guide snapshot 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use Support examples using AWS CLI: describe-trusted-advisor-check-refresh-statuses.

## describe-trusted-advisor-check-refresh-statuses

<a name="support_DescribeTrustedAdvisorCheckRefreshStatuses_cli_topic"></a>

The following code example shows how to use describe-trusted-advisor-check-refresh-statuses.

AWS CLI
To list the refresh statuses of AWS Trusted Advisor checks
The following describe-trusted-advisor-check-refresh-statuses example lists the refresh statuses for two Trusted Advisor checks: Amazon S3 Bucket Permissions and IAM Use.

```
aws support describe-trusted-advisor-check-refresh-statuses \
    --check-ids {{"Pfx0RwqBli"}} {{"zXCkfM1nI3"}}
```
Output:

```
{
    "statuses": [
        {
            "checkId": "Pfx0RwqBli",
            "status": "none",
            "millisUntilNextRefreshable": 0
        },
        {
            "checkId": "zXCkfM1nI3",
            "status": "none",
            "millisUntilNextRefreshable": 0
        }
    ]
}
```
For more information, see [AWS Trusted Advisor](https://docs.aws.amazon.com/awssupport/latest/user/trusted-advisor.html) in the *AWS Support User Guide*.
+  For API details, see [DescribeTrustedAdvisorCheckRefreshStatuses](https://awscli.amazonaws.com/v2/documentation/api/latest/reference/support/describe-trusted-advisor-check-refresh-statuses.html) in *AWS CLI Command Reference*.

## describe-trusted-advisor-check-result

<a name="support_DescribeTrustedAdvisorCheckResult_cli_topic"></a>

The following code example shows how to use describe-trusted-advisor-check-result.

AWS CLI
To list the results of an AWS Trusted Advisor check
The following describe-trusted-advisor-check-result example lists the results of the IAM Use check.

```
aws support describe-trusted-advisor-check-result \
    --check-id {{"zXCkfM1nI3"}}
```
Output:

```
{
    "result": {
        "checkId": "zXCkfM1nI3",
        "timestamp": "2020-05-13T21:38:05Z",
        "status": "ok",
        "resourcesSummary": {
            "resourcesProcessed": 1,
            "resourcesFlagged": 0,
            "resourcesIgnored": 0,
            "resourcesSuppressed": 0
        },
        "categorySpecificSummary": {
            "costOptimizing": {
                "estimatedMonthlySavings": 0.0,
                "estimatedPercentMonthlySavings": 0.0
            }
        },
        "flaggedResources": [
            {
                "status": "ok",
                "resourceId": "47DEQpj8HBSa-_TImW-5JCeuQeRkm5NMpJWZEXAMPLE",
                "isSuppressed": false
            }
        ]
    }
}
```
For more information, see [AWS Trusted Advisor](https://docs.aws.amazon.com/awssupport/latest/user/trusted-advisor.html) in the *AWS Support User Guide*.
+  For API details, see [DescribeTrustedAdvisorCheckResult](https://awscli.amazonaws.com/v2/documentation/api/latest/reference/support/describe-trusted-advisor-check-result.html) in *AWS CLI Command Reference*.

## describe-trusted-advisor-check-summaries

<a name="support_DescribeTrustedAdvisorCheckSummaries_cli_topic"></a>

The following code example shows how to use describe-trusted-advisor-check-summaries.

AWS CLI
To list the summaries of AWS Trusted Advisor checks
The following describe-trusted-advisor-check-summaries example lists the results for two Trusted Advisor checks: Amazon S3 Bucket Permissions and IAM Use.

```
aws support describe-trusted-advisor-check-summaries \
    --check-ids {{"Pfx0RwqBli"}} {{"zXCkfM1nI3"}}
```
Output:
