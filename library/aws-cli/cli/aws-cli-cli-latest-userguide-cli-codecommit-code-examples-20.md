---
title: "CodeCommit examples using AWS CLI: get-repository"
category: cli
audience: agent
tags: ["aws-cli"]
source_url: https://docs.aws.amazon.com/cli/latest/userguide/cli_codecommit_code_examples.md
last_reviewed: 2026-11-25
verified_against: "AWS CLI v2 user guide snapshot 2026-11-25"
task: "Use CodeCommit examples using AWS CLI: get-repository."
relates_to:
  - by-subject/aws-cli/cli/aws-cli-cli-latest-userguide-cli-codecommit-code-examples.md
  - by-subject/aws-cli/cli/aws-cli-cli-latest-userguide-cli-codecommit-code-examples-19.md
  - by-subject/aws-cli/cli/aws-cli-cli-latest-userguide-cli-codecommit-code-examples-21.md
---

# CodeCommit examples using AWS CLI

> Source: https://docs.aws.amazon.com/cli/latest/userguide/cli_codecommit_code_examples.md · Verified against: AWS CLI v2 user guide snapshot 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use CodeCommit examples using AWS CLI: get-repository.

## get-repository

<a name="codecommit_GetRepository_cli_topic"></a>

The following code example shows how to use get-repository.

AWS CLI
To get information about a repository
The following get-repository example displays details about an AWS CodeCommit repository.

```
aws codecommit get-repository \
    --repository-name {{MyDemoRepo}}
```
Output:

```
{
    "repositoryMetadata": {
        "creationDate": 1429203623.625,
        "defaultBranch": "main",
        "repositoryName": "MyDemoRepo",
        "cloneUrlSsh": "ssh://git-codecommit.us-west-2.amazonaws.com/v1/repos/v1/repos/MyDemoRepo",
        "lastModifiedDate": 1430783812.0869999,
        "repositoryDescription": "My demonstration repository",
        "cloneUrlHttp": "https://codecommit.us-west-2.amazonaws.com/v1/repos/MyDemoRepo",
        "repositoryId": "a1b2c3d4-5678-90ab-cdef-EXAMPLE11111",
        "Arn": "arn:aws:codecommit:us-west-2:123456789012:MyDemoRepo",
        "accountId": "123456789012"
    }
}
```
For more information, see [View CodeCommit repository details](https://docs.aws.amazon.com/codecommit/latest/userguide/how-to-view-repository-details.html) in the *AWS CodeCommit User Guide*.
+  For API details, see [GetRepository](https://awscli.amazonaws.com/v2/documentation/api/latest/reference/codecommit/get-repository.html) in *AWS CLI Command Reference*.

## list-approval-rule-templates

<a name="codecommit_ListApprovalRuleTemplates_cli_topic"></a>

The following code example shows how to use list-approval-rule-templates.

AWS CLI
To list all approval rule templates in an AWS Region
The following list-approval-rule-templates example lists all approval rule templates in the specified Region. If no AWS Region is specified as a parameter, the command returns approval rule templates for the region specified in the AWS CLI profile used to run the command.

```
aws codecommit list-approval-rule-templates \
    --region {{us-west-2}}
```
Output:

```
{
    "approvalRuleTemplateNames": [
        "2-approver-rule-for-main",
        "1-approver-rule-for-all-pull-requests"
    ]
}
```
For more information, see [Manage Approval Rule Templates](https://docs.aws.amazon.com/codecommit/latest/userguide/how-to-manage-templates.html#list-templates) in the *AWS CodeCommit User Guide*.
+  For API details, see [ListApprovalRuleTemplates](https://awscli.amazonaws.com/v2/documentation/api/latest/reference/codecommit/list-approval-rule-templates.html) in *AWS CLI Command Reference*.

## list-associated-approval-rule-templates-for-repository

<a name="codecommit_ListAssociatedApprovalRuleTemplatesForRepository_cli_topic"></a>

The following code example shows how to use list-associated-approval-rule-templates-for-repository.

AWS CLI
To list all templates associated with a repository
The following list-associated-approval-rule-templates-for-repository example lists all approval rule templates associated with a repository named MyDemoRepo.

```
aws codecommit list-associated-approval-rule-templates-for-repository \
    --repository-name {{MyDemoRepo}}
```
Output:

```
{
    "approvalRuleTemplateNames": [
        "2-approver-rule-for-main",
        "1-approver-rule-for-all-pull-requests"
    ]
}
```
For more information, see [Manage Approval Rule Templates](https://docs.aws.amazon.com/codecommit/latest/userguide/how-to-manage-templates.html#list-associated-templates) in the *AWS CodeCommit User Guide*.
+  For API details, see [ListAssociatedApprovalRuleTemplatesForRepository](https://awscli.amazonaws.com/v2/documentation/api/latest/reference/codecommit/list-associated-approval-rule-templates-for-repository.html) in *AWS CLI Command Reference*.
