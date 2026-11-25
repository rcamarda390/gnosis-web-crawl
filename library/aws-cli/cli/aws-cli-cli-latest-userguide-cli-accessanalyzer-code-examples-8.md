---
title: "IAM Access Analyzer examples using AWS CLI: list-access-previews"
category: cli
audience: agent
tags: ["aws-cli"]
source_url: https://docs.aws.amazon.com/cli/latest/userguide/cli_accessanalyzer_code_examples.md
last_reviewed: 2026-11-25
verified_against: "AWS CLI v2 user guide snapshot 2026-11-25"
task: "Use IAM Access Analyzer examples using AWS CLI: list-access-previews."
relates_to:
  - by-subject/aws-cli/cli/aws-cli-cli-latest-userguide-cli-accessanalyzer-code-examples.md
  - by-subject/aws-cli/cli/aws-cli-cli-latest-userguide-cli-accessanalyzer-code-examples-7.md
  - by-subject/aws-cli/cli/aws-cli-cli-latest-userguide-cli-accessanalyzer-code-examples-9.md
---

# IAM Access Analyzer examples using AWS CLI

> Source: https://docs.aws.amazon.com/cli/latest/userguide/cli_accessanalyzer_code_examples.md · Verified against: AWS CLI v2 user guide snapshot 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use IAM Access Analyzer examples using AWS CLI: list-access-previews.

## list-access-previews

<a name="accessanalyzer_ListAccessPreviews_cli_topic"></a>

The following code example shows how to use list-access-previews.

AWS CLI
To retrieve a list of access previews for the specified analyzer
The following list-access-previews example retrieves a list of access previews for the specified analyzer in your AWS account.

```
aws accessanalyzer list-access-previews \
    --analyzer-arn {{arn:aws:access-analyzer:us-west-2:123456789012:analyzer/ConsoleAnalyzer-account}}
```
Output:

```
{
    "accessPreviews": [
        {
            "id": "a1b2c3d4-5678-90ab-cdef-EXAMPLE11111",
            "analyzerArn": "arn:aws:access-analyzer:us-west-2:123456789012:analyzer/ConsoleAnalyzer-account",
            "createdAt": "2024-02-17T00:18:44+00:00",
            "status": "COMPLETED"
        }
    ]
}
```
For more information, see [Previewing access with IAM Access Analyzer APIs](https://docs.aws.amazon.com/IAM/latest/UserGuide/access-analyzer-preview-access-apis.html) in the *AWS IAM User Guide*.
+  For API details, see [ListAccessPreviews](https://awscli.amazonaws.com/v2/documentation/api/latest/reference/accessanalyzer/list-access-previews.html) in *AWS CLI Command Reference*.

## list-analyzed-resources

<a name="accessanalyzer_ListAnalyzedResources_cli_topic"></a>

The following code example shows how to use list-analyzed-resources.

AWS CLI
To list the available widgets
The following list-analyzed-resources example lists the available widgets in your AWS account.

```
aws accessanalyzer list-analyzed-resources \
    --analyzer-arn {{arn:aws:access-analyzer:us-west-2:123456789012:analyzer/ConsoleAnalyzer-account}} \
    --resource-type {{AWS::IAM::Role}}
```
Output:

```
{
    "analyzedResources": [
        {
            "resourceArn": "arn:aws:sns:us-west-2:123456789012:Validation-Email",
            "resourceOwnerAccount": "123456789012",
            "resourceType": "AWS::SNS::Topic"
        },
        {
            "resourceArn": "arn:aws:sns:us-west-2:123456789012:admin-alerts",
            "resourceOwnerAccount": "123456789012",
            "resourceType": "AWS::SNS::Topic"
        },
        {
            "resourceArn": "arn:aws:sns:us-west-2:123456789012:config-topic",
            "resourceOwnerAccount": "123456789012",
            "resourceType": "AWS::SNS::Topic"
        },
        {
            "resourceArn": "arn:aws:sns:us-west-2:123456789012:inspector-topic",
            "resourceOwnerAccount": "123456789012",
            "resourceType": "AWS::SNS::Topic"
        }
    ]
}
```
For more information, see [Using AWS Identity and Access Management Access Analyzer](https://docs.aws.amazon.com/IAM/latest/UserGuide/what-is-access-analyzer.html) in the *AWS IAM User Guide*.
+  For API details, see [ListAnalyzedResources](https://awscli.amazonaws.com/v2/documentation/api/latest/reference/accessanalyzer/list-analyzed-resources.html) in *AWS CLI Command Reference*.

## list-analyzers

<a name="accessanalyzer_ListAnalyzers_cli_topic"></a>

The following code example shows how to use list-analyzers.

AWS CLI
To retrieve a list of analyzers
The following list-analyzers example retrieves a list of analyzers in your AWS account.

```
aws accessanalyzer list-analyzers
```
Output:
