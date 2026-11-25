---
title: "CodeBuild examples using AWS CLI: list-projects"
category: cli
audience: agent
tags: ["aws-cli"]
source_url: https://docs.aws.amazon.com/cli/latest/userguide/cli_codebuild_code_examples.md
last_reviewed: 2026-11-25
verified_against: "AWS CLI v2 user guide snapshot 2026-11-25"
task: "Use CodeBuild examples using AWS CLI: list-projects."
relates_to:
  - by-subject/aws-cli/cli/aws-cli-cli-latest-userguide-cli-codebuild-code-examples.md
  - by-subject/aws-cli/cli/aws-cli-cli-latest-userguide-cli-codebuild-code-examples-15.md
  - by-subject/aws-cli/cli/aws-cli-cli-latest-userguide-cli-codebuild-code-examples-17.md
---

# CodeBuild examples using AWS CLI

> Source: https://docs.aws.amazon.com/cli/latest/userguide/cli_codebuild_code_examples.md · Verified against: AWS CLI v2 user guide snapshot 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use CodeBuild examples using AWS CLI: list-projects.

## list-projects

<a name="codebuild_ListProjects_cli_topic"></a>

The following code example shows how to use list-projects.

AWS CLI
To get a list of AWS CodeBuild build project names.
The following list-projects example gets a list of CodeBuild build projects sorted by name in ascending order.

```
aws codebuild list-projects \
    --sort-by {{NAME}} \
    --sort-order {{ASCENDING}}
```
Output:

```
{
    "nextToken": "Ci33ACF6...The full token has been omitted for brevity...U+AkMx8=",
    "projects": [
        "codebuild-demo-project",
        "codebuild-demo-project2",
        "codebuild-demo-project99"
    ]
}
```
The output includes a nextToken value which indicates that there is more output available.
Run this command again and provide the nextToken value from the previous response as a parameter to get the next part of the output. Repeat until you don't receive a nextToken value in the response.

```
aws codebuild list-projects \
    --sort-by {{NAME}} \
    --sort-order {{ASCENDING}} \
    --next-token {{"Ci33ACF6...The full token has been omitted for brevity...U+AkMx8="}}
```
Output:

```
{
    "projects": [
        "codebuild-demo-project100",
        "codebuild-demo-project101",
        "codebuild-demo-project122"
    ]
}
```
For more information, see [View build project names in AWS CodeBuild](https://docs.aws.amazon.com/codebuild/latest/userguide/view-project-list.html#view-project-list-cli) in the *AWS CodeBuild User Guide*.
+  For API details, see [ListProjects](https://awscli.amazonaws.com/v2/documentation/api/latest/reference/codebuild/list-projects.html) in *AWS CLI Command Reference*.

## list-report-groups

<a name="codebuild_ListReportGroups_cli_topic"></a>

The following code example shows how to use list-report-groups.

AWS CLI
To get a list of the report group ARNs in AWS CodeBuild.
The following list-report-groups example retrieves the report group ARNs for the account in the region.

```
aws codebuild list-report-groups
```
Output:

```
{
    "reportGroups": [
        "arn:aws:codebuild:<region-ID>:<user-ID>:report-group/report-group-1",
        "arn:aws:codebuild:<region-ID>:<user-ID>:report-group/report-group-2",
        "arn:aws:codebuild:<region-ID>:<user-ID>:report-group/report-group-3"
    ]
}
```
For more information, see [Working with report groups](https://docs.aws.amazon.com/codebuild/latest/userguide/test-report-group.html) in the *AWS CodeBuild User Guide*.
+  For API details, see [ListReportGroups](https://awscli.amazonaws.com/v2/documentation/api/latest/reference/codebuild/list-report-groups.html) in *AWS CLI Command Reference*.

## list-reports-for-report-group

<a name="codebuild_ListReportsForReportGroup_cli_topic"></a>

The following code example shows how to use list-reports-for-report-group.

AWS CLI
To get a list of the reports in a report group in AWS CodeBuild.
The following list-reports-for-report-group example retrieves the reports in the specified report group for the account in the region.

```
aws codebuild list-reports-for-report-group \
    --report-group-arn {{arn:aws:codebuild:<region-ID>:<user-ID>:report-group/<report-group-name>}}
```
Output:

```
{
    "reports": [
        "arn:aws:codebuild:<region-ID>:<user-ID>:report/report-1",
        "arn:aws:codebuild:<region-ID>:<user-ID>:report/report-2",
        "arn:aws:codebuild:<region-ID>:<user-ID>:report/report-3"
    ]
}
```
For more information, see [Working with report groups](https://docs.aws.amazon.com/codebuild/latest/userguide/test-report-group.html) in the *AWS CodeBuild User Guide*.
+  For API details, see [ListReportsForReportGroup](https://awscli.amazonaws.com/v2/documentation/api/latest/reference/codebuild/list-reports-for-report-group.html) in *AWS CLI Command Reference*.
