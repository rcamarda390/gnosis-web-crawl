---
title: "IAM Access Analyzer examples using AWS CLI: get-analyzed-resource"
category: cli
audience: agent
tags: ["aws-cli"]
source_url: https://docs.aws.amazon.com/cli/latest/userguide/cli_accessanalyzer_code_examples.md
last_reviewed: 2026-11-25
verified_against: "AWS CLI v2 user guide snapshot 2026-11-25"
task: "Use IAM Access Analyzer examples using AWS CLI: get-analyzed-resource."
relates_to:
  - by-subject/aws-cli/cli/aws-cli-cli-latest-userguide-cli-accessanalyzer-code-examples.md
  - by-subject/aws-cli/cli/aws-cli-cli-latest-userguide-cli-accessanalyzer-code-examples-4.md
  - by-subject/aws-cli/cli/aws-cli-cli-latest-userguide-cli-accessanalyzer-code-examples-6.md
---

# IAM Access Analyzer examples using AWS CLI

> Source: https://docs.aws.amazon.com/cli/latest/userguide/cli_accessanalyzer_code_examples.md · Verified against: AWS CLI v2 user guide snapshot 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use IAM Access Analyzer examples using AWS CLI: get-analyzed-resource.

## get-analyzed-resource

<a name="accessanalyzer_GetAnalyzedResource_cli_topic"></a>

The following code example shows how to use get-analyzed-resource.

AWS CLI
To retrieve information about a resource that was analyzed
The following get-analyzed-resource example retrieves information about a resource that was analyzed in your AWS account.

```
aws accessanalyzer get-analyzed-resource \
    --analyzer-arn {{arn:aws:access-analyzer:us-west-2:123456789012:analyzer/ConsoleAnalyzer-account}} \
    --resource-arn {{arn:aws:s3:::amzn-s3-demo-bucket}}
```
Output:

```
{
    "resource": {
        "analyzedAt": "2024-02-15T18:01:53.002000+00:00",
        "isPublic": false,
        "resourceArn": "arn:aws:s3:::amzn-s3-demo-bucket",
        "resourceOwnerAccount": "123456789012",
        "resourceType": "AWS::S3::Bucket"
    }
}
```
For more information, see [Using AWS Identity and Access Management Access Analyzer](https://docs.aws.amazon.com/IAM/latest/UserGuide/what-is-access-analyzer.html) in the *AWS IAM User Guide*.
+  For API details, see [GetAnalyzedResource](https://awscli.amazonaws.com/v2/documentation/api/latest/reference/accessanalyzer/get-analyzed-resource.html) in *AWS CLI Command Reference*.

## get-analyzer

<a name="accessanalyzer_GetAnalyzer_cli_topic"></a>

The following code example shows how to use get-analyzer.

AWS CLI
To retrieve information about the specified analyzer
The following get-analyzer example retrieves information about the specified analyzer in your AWS account.

```
aws accessanalyzer get-analyzer \
    --analyzer-name {{ConsoleAnalyzer-account}}
```
Output:

```
{
    "analyzer": {
        "arn": "arn:aws:access-analyzer:us-west-2:123456789012:analyzer/ConsoleAnalyzer-account",
        "createdAt": "2019-12-03T07:28:17+00:00",
        "lastResourceAnalyzed": "arn:aws:sns:us-west-2:123456789012:config-topic",
        "lastResourceAnalyzedAt": "2024-02-15T18:01:53.003000+00:00",
        "name": "ConsoleAnalyzer-account",
        "status": "ACTIVE",
        "tags": {
            "auto-delete": "no"
        },
        "type": "ACCOUNT"
    }
}
```
For more information, see [Using AWS Identity and Access Management Access Analyzer](https://docs.aws.amazon.com/IAM/latest/UserGuide/what-is-access-analyzer.html) in the *AWS IAM User Guide*.
+  For API details, see [GetAnalyzer](https://awscli.amazonaws.com/v2/documentation/api/latest/reference/accessanalyzer/get-analyzer.html) in *AWS CLI Command Reference*.

## get-archive-rule

<a name="accessanalyzer_GetArchiveRule_cli_topic"></a>

The following code example shows how to use get-archive-rule.

AWS CLI
To retrieve information about an archive rule
The following get-archive-rule example retrieves information about an archive rule in your AWS account.

```
aws accessanalyzer get-archive-rule \
    --analyzer-name {{UnusedAccess-ConsoleAnalyzer-organization}} \
    --rule-name {{MyArchiveRule}}
```
Output:

```
{
    "archiveRule": {
        "createdAt": "2024-02-15T00:49:27+00:00",
        "filter": {
            "resource": {
                "contains": [
                    "Cognito"
                ]
            },
            "resourceType": {
                "eq": [
                    "AWS::IAM::Role"
                ]
            }
        },
        "ruleName": "MyArchiveRule",
        "updatedAt": "2024-02-15T00:49:27+00:00"
    }
}
```
For more information, see [Archive rules](https://docs.aws.amazon.com/IAM/latest/UserGuide/access-analyzer-archive-rules.html) in the *AWS IAM User Guide*.
+  For API details, see [GetArchiveRule](https://awscli.amazonaws.com/v2/documentation/api/latest/reference/accessanalyzer/get-archive-rule.html) in *AWS CLI Command Reference*.
