---
title: "Amazon Inspector examples using AWS CLI: list-assessment-run-agents (cont. 2)"
category: cli
audience: agent
tags: ["aws-cli"]
source_url: https://docs.aws.amazon.com/cli/latest/userguide/cli_inspector2_code_examples.md
last_reviewed: 2026-11-25
verified_against: "AWS CLI v2 user guide snapshot 2026-11-25"
task: "Use Amazon Inspector examples using AWS CLI: list-assessment-run-agents (cont. 2)."
relates_to:
  - by-subject/aws-cli/cli/aws-cli-cli-latest-userguide-cli-inspector2-code-examples.md
  - by-subject/aws-cli/cli/aws-cli-cli-latest-userguide-cli-inspector2-code-examples-10.md
  - by-subject/aws-cli/cli/aws-cli-cli-latest-userguide-cli-inspector2-code-examples-12.md
---

# Amazon Inspector examples using AWS CLI

> Source: https://docs.aws.amazon.com/cli/latest/userguide/cli_inspector2_code_examples.md · Verified against: AWS CLI v2 user guide snapshot 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use Amazon Inspector examples using AWS CLI: list-assessment-run-agents (cont. 2).

## list-assessment-run-agents (cont. 2)

+  For API details, see [ListAssessmentRunAgents](https://awscli.amazonaws.com/v2/documentation/api/latest/reference/inspector/list-assessment-run-agents.html) in *AWS CLI Command Reference*.

## list-assessment-runs

<a name="inspector_ListAssessmentRuns_cli_topic"></a>

The following code example shows how to use list-assessment-runs.

AWS CLI
To list assessment runs
The following list-assessment-runs example lists all existing assessment runs.

```
aws inspector list-assessment-runs
```
Output:

```
{
    "assessmentRunArns": [
        "arn:aws:inspector:us-west-2:123456789012:target/0-0kFIPusq/template/0-4r1V2mAw/run/0-MKkpXXPE",
        "arn:aws:inspector:us-west-2:123456789012:target/0-0kFIPusq/template/0-4r1V2mAw/run/0-v5D6fI3v"
    ]
}
```
+  For API details, see [ListAssessmentRuns](https://awscli.amazonaws.com/v2/documentation/api/latest/reference/inspector/list-assessment-runs.html) in *AWS CLI Command Reference*.

## list-assessment-targets

<a name="inspector_ListAssessmentTargets_cli_topic"></a>

The following code example shows how to use list-assessment-targets.

AWS CLI
To list assessment targets
The following list-assessment-targets example lists all existing assessment targets.

```
aws inspector list-assessment-targets
```
Output:

```
{
    "assessmentTargetArns": [
        "arn:aws:inspector:us-west-2:123456789012:target/0-0kFIPusq"
    ]
}
```
+  For API details, see [ListAssessmentTargets](https://awscli.amazonaws.com/v2/documentation/api/latest/reference/inspector/list-assessment-targets.html) in *AWS CLI Command Reference*.

## list-assessment-templates

<a name="inspector_ListAssessmentTemplates_cli_topic"></a>

The following code example shows how to use list-assessment-templates.

AWS CLI
To list assessment templates
The following list-assessment-templates example lists all existing assessment templates.

```
aws inspector list-assessment-templates
```
Output:

```
{
    "assessmentTemplateArns": [
        "arn:aws:inspector:us-west-2:123456789012:target/0-0kFIPusq/template/0-4r1V2mAw",
        "arn:aws:inspector:us-west-2:123456789012:target/0-0kFIPusq/template/0-Uza6ihLh"
    ]
}
```
+  For API details, see [ListAssessmentTemplates](https://awscli.amazonaws.com/v2/documentation/api/latest/reference/inspector/list-assessment-templates.html) in *AWS CLI Command Reference*.

## list-coverage-statistics

<a name="inspector2_ListCoverageStatistics_cli_topic"></a>

The following code example shows how to use list-coverage-statistics.

AWS CLI
Example 1: To list coverage statistics by groups
The following list-coverage-statistics example lists the coverage statistics of your AWS environment by groups.

```
aws inspector2 list-coverage-statistics \
    --group-by {{RESOURCE_TYPE}}
```
Output:

```
{
    "countsByGroup": [
        {
            "count": 56,
            "groupKey": "AWS_LAMBDA_FUNCTION"
        },
        {
            "count": 27,
            "groupKey": "AWS_ECR_REPOSITORY"
        },
        {
            "count": 18,
            "groupKey": "AWS_EC2_INSTANCE"
        },
        {
            "count": 3,
            "groupKey": "AWS_ECR_CONTAINER_IMAGE"
        },
        {
            "count": 1,
            "groupKey": "AWS_ACCOUNT"
        }
    ],
    "totalCounts": 105
}
```
For more information, see [Assessing Amazon Inspector coverage of your AWS environment](https://docs.aws.amazon.com/inspector/latest/user/assessing-coverage.html) in the *Amazon Inspector User Guide*.
Example 2: To list coverage statistics by resource type
The following list-coverage-statistics example lists the coverage statistics of your AWS environment by resource type.

```
aws inspector2 list-coverage-statistics \
    --filter-criteria '{{{"resourceType":[{"comparison":"EQUALS","value":"AWS_ECR_REPOSITORY"}]}}}' \
    --group-by {{SCAN_STATUS_REASON}}
```
Output:
