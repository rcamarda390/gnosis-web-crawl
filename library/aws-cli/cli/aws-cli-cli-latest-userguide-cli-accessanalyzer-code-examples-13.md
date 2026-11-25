---
title: "IAM Access Analyzer examples using AWS CLI: untag-resource"
category: cli
audience: agent
tags: ["aws-cli"]
source_url: https://docs.aws.amazon.com/cli/latest/userguide/cli_accessanalyzer_code_examples.md
last_reviewed: 2026-11-25
verified_against: "AWS CLI v2 user guide snapshot 2026-11-25"
task: "Use IAM Access Analyzer examples using AWS CLI: untag-resource."
relates_to:
  - by-subject/aws-cli/cli/aws-cli-cli-latest-userguide-cli-accessanalyzer-code-examples.md
  - by-subject/aws-cli/cli/aws-cli-cli-latest-userguide-cli-accessanalyzer-code-examples-12.md
  - by-subject/aws-cli/cli/aws-cli-cli-latest-userguide-cli-accessanalyzer-code-examples-14.md
---

# IAM Access Analyzer examples using AWS CLI

> Source: https://docs.aws.amazon.com/cli/latest/userguide/cli_accessanalyzer_code_examples.md · Verified against: AWS CLI v2 user guide snapshot 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use IAM Access Analyzer examples using AWS CLI: untag-resource.

## untag-resource

<a name="accessanalyzer_UntagResource_cli_topic"></a>

The following code example shows how to use untag-resource.

AWS CLI
To remove tags from the specified resources
The following untag-resource example removes tags from the specified resource in your AWS account.

```
aws accessanalyzer untag-resource \
    --resource-arn {{arn:aws:access-analyzer:us-west-2:123456789012:analyzer/ConsoleAnalyzer-account}} \
    --tag-keys {{Environment}} {{Purpose}}
```
This command produces no output.
For more information, see [Using AWS Identity and Access Management Access Analyzer](https://docs.aws.amazon.com/IAM/latest/UserGuide/what-is-access-analyzer.html) in the *AWS IAM User Guide*.
+  For API details, see [UntagResource](https://awscli.amazonaws.com/v2/documentation/api/latest/reference/accessanalyzer/untag-resource.html) in *AWS CLI Command Reference*.

## update-archive-rule

<a name="accessanalyzer_UpdateArchiveRule_cli_topic"></a>

The following code example shows how to use update-archive-rule.

AWS CLI
To update the criteria and values for the specified archive rule
The following update-archive-rule example updates the criteria and values for the specified archive rule in your AWS account.

```
aws accessanalyzer update-archive-rule \
    --analyzer-name {{UnusedAccess-ConsoleAnalyzer-organization}} \
    --rule-name {{MyArchiveRule}} \
    --filter '{{{"resource": {"contains": ["Cognito"]}, "resourceType": {"eq": ["AWS::IAM::Role"]}}}}'
```
This command produces no output.
For more information, see [Archive rules](https://docs.aws.amazon.com/IAM/latest/UserGuide/access-analyzer-archive-rules.html) in the *AWS IAM User Guide*.
+  For API details, see [UpdateArchiveRule](https://awscli.amazonaws.com/v2/documentation/api/latest/reference/accessanalyzer/update-archive-rule.html) in *AWS CLI Command Reference*.

## update-findings

<a name="accessanalyzer_UpdateFindings_cli_topic"></a>

The following code example shows how to use update-findings.

AWS CLI
To update the status for the specified findings
The following update-findings example updates the status for the specified findings in your AWS account.

```
aws accessanalyzer update-findings \
    --analyzer-arn {{arn:aws:access-analyzer:us-west-2:123456789012:analyzer/UnusedAccess-ConsoleAnalyzer-organization}} \
    --ids {{a1b2c3d4-5678-90ab-cdef-EXAMPLE11111}} {{a1b2c3d4-5678-90ab-cdef-EXAMPLE22222}} \
    --status {{ARCHIVED}}
```
This command produces no output.
For more information, see [Using AWS Identity and Access Management Access Analyzer](https://docs.aws.amazon.com/IAM/latest/UserGuide/what-is-access-analyzer.html) in the *AWS IAM User Guide*.
+  For API details, see [UpdateFindings](https://awscli.amazonaws.com/v2/documentation/api/latest/reference/accessanalyzer/update-findings.html) in *AWS CLI Command Reference*.
