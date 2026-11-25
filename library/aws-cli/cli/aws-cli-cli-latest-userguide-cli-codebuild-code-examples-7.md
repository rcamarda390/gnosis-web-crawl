---
title: "CodeBuild examples using AWS CLI: batch-get-report-groups"
category: cli
audience: agent
tags: ["aws-cli"]
source_url: https://docs.aws.amazon.com/cli/latest/userguide/cli_codebuild_code_examples.md
last_reviewed: 2026-11-25
verified_against: "AWS CLI v2 user guide snapshot 2026-11-25"
task: "Use CodeBuild examples using AWS CLI: batch-get-report-groups."
relates_to:
  - by-subject/aws-cli/cli/aws-cli-cli-latest-userguide-cli-codebuild-code-examples.md
  - by-subject/aws-cli/cli/aws-cli-cli-latest-userguide-cli-codebuild-code-examples-6.md
  - by-subject/aws-cli/cli/aws-cli-cli-latest-userguide-cli-codebuild-code-examples-8.md
---

# CodeBuild examples using AWS CLI

> Source: https://docs.aws.amazon.com/cli/latest/userguide/cli_codebuild_code_examples.md · Verified against: AWS CLI v2 user guide snapshot 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use CodeBuild examples using AWS CLI: batch-get-report-groups.

## batch-get-report-groups

<a name="codebuild_BatchGetReportGroups_cli_topic"></a>

The following code example shows how to use batch-get-report-groups.

AWS CLI
To get information about one or more report groups in AWS CodeBuild.
The following batch-get-report-groups example retrieves information about the report group with the specified ARN.

```
aws codebuild batch-get-report-groups \
    --report-group-arns {{arn:aws:codebuild:<region-ID>:<user-ID>:report-group/<report-group-name>}}
```
Output:

```
{
    "reportGroups": [
        {
            "arn": "arn:aws:codebuild:<region-ID>:<user-ID>:report-group/<report-group-name>",
            "name": "report-group-name",
            "type": "TEST",
            "exportConfig": {
                "exportConfigType": "NO_EXPORT"
            },
            "created": "2020-10-01T18:04:08.466000+00:00",
            "lastModified": "2020-10-01T18:04:08.466000+00:00",
            "tags": []
        }
    ],
    "reportGroupsNotFound": []
}
```
For more information, see [Working with report groups](https://docs.aws.amazon.com/codebuild/latest/userguide/test-report-group.html) in the *AWS CodeBuild User Guide*.
+  For API details, see [BatchGetReportGroups](https://awscli.amazonaws.com/v2/documentation/api/latest/reference/codebuild/batch-get-report-groups.html) in *AWS CLI Command Reference*.

## batch-get-reports

<a name="codebuild_BatchGetReports_cli_topic"></a>

The following code example shows how to use batch-get-reports.

AWS CLI
To get information about one or more reports in AWS CodeBuild.
The following batch-get-reports example retrieves information about the reports with the specified ARNs.

```
aws codebuild batch-get-reports \
    --report-arns {{arn:aws:codebuild:<region-ID>:<user-ID>:report/<report-group-name>:<report}} {{1}} {{ID>}} {{arn:aws:codebuild:<region-ID>:<user-ID>:report/<report-group-name>:<report}} {{2}} {{ID>}}
```
Output:

## batch-get-reports (cont. 1)

```
{
    "reports": [
        {
            "arn": "arn:aws:codebuild:<region-ID>:<user-ID>:report/<report-group-name>:<report 1 ID>",
            "type": "TEST",
            "name": "<report-group-name>",
            "reportGroupArn": "arn:aws:codebuild:<region-ID>:<user-ID>:report-group/<report-group-name>",
            "executionId": "arn:aws:codebuild:<region-ID>:<user-ID>:build/test-reports:<ID>",
            "status": "FAILED",
            "created": "2020-10-01T11:25:22.531000-07:00",
            "expired": "2020-10-31T11:25:22-07:00",
            "exportConfig": {
                "exportConfigType": "NO_EXPORT"
            },
            "truncated": false,
            "testSummary": {
                "total": 28,
                "statusCounts": {
                    "ERROR": 5,
                    "FAILED": 1,
                    "SKIPPED": 4,
                    "SUCCEEDED": 18,
                    "UNKNOWN": 0
                },
                "durationInNanoSeconds": 94000000
            }
        },
        {
            "arn": "arn:aws:codebuild:<region-ID>:<user-ID>:report/<report-group-name>:<report 2 ID>",
            "type": "TEST",
            "name": "<report-group-name>",
            "reportGroupArn": "arn:aws:codebuild:<region-ID>:<user-ID>:report-group/<report-group-name>",
            "executionId": "arn:aws:codebuild:<region-ID>:<user-ID>:build/test-reports:<ID>",
            "status": "FAILED",
            "created": "2020-10-01T11:13:05.816000-07:00",
            "expired": "2020-10-31T11:13:05-07:00",
            "exportConfig": {
                "exportConfigType": "NO_EXPORT"
            },
            "truncated": false,
            "testSummary": {
                "total": 28,
                "statusCounts": {
                    "ERROR": 5,
                    "FAILED": 1,
                    "SKIPPED": 4,
                    "SUCCEEDED": 18,
                    "UNKNOWN": 0
                },
                "durationInNanoSeconds": 94000000
            }
        }
    ],
    "reportsNotFound": []
}
```
