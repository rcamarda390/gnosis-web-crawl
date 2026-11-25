---
title: "CodeCommit examples using AWS CLI: list-branches"
category: cli
audience: agent
tags: ["aws-cli"]
source_url: https://docs.aws.amazon.com/cli/latest/userguide/cli_codecommit_code_examples.md
last_reviewed: 2026-11-25
verified_against: "AWS CLI v2 user guide snapshot 2026-11-25"
task: "Use CodeCommit examples using AWS CLI: list-branches."
relates_to:
  - by-subject/aws-cli/cli/aws-cli-cli-latest-userguide-cli-codecommit-code-examples.md
  - by-subject/aws-cli/cli/aws-cli-cli-latest-userguide-cli-codecommit-code-examples-20.md
  - by-subject/aws-cli/cli/aws-cli-cli-latest-userguide-cli-codecommit-code-examples-22.md
---

# CodeCommit examples using AWS CLI

> Source: https://docs.aws.amazon.com/cli/latest/userguide/cli_codecommit_code_examples.md · Verified against: AWS CLI v2 user guide snapshot 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use CodeCommit examples using AWS CLI: list-branches.

## list-branches

<a name="codecommit_ListBranches_cli_topic"></a>

The following code example shows how to use list-branches.

AWS CLI
To view a list of branch names
The following list-branches example lists all branch names in an AWS CodeCommit repository.

```
aws codecommit list-branches \
    --repository-name {{MyDemoRepo}}
```
Output:

```
{
    "branches": [
        "MyNewBranch",
        "main"
    ]
}
```
For more information, see [View branch details in AWS CodeCommit](https://docs.aws.amazon.com/codecommit/latest/userguide/how-to-view-branch-details.html) in the *AWS CodeCommit User Guide*.
+  For API details, see [ListBranches](https://awscli.amazonaws.com/v2/documentation/api/latest/reference/codecommit/list-branches.html) in *AWS CLI Command Reference*.

## list-pull-requests

<a name="codecommit_ListPullRequests_cli_topic"></a>

The following code example shows how to use list-pull-requests.

AWS CLI
To view a list of pull requests in a repository
The following list-pull-requests example lists pull requests created by an IAM user with the ARN arn:aws:iam::123456789012:user/Li_Juan and the status of CLOSED in an AWS CodeCommit repository named MyDemoRepo.

```
aws codecommit list-pull-requests \
    --author-arn {{arn:aws:iam::123456789012:user/Li_Juan}} \
    --pull-request-status {{CLOSED}} \
    --repository-name {{MyDemoRepo}}
```
Output:

```
{
    "nextToken": "",
    "pullRequestIds": ["2","12","16","22","23","35","30","39","47"]
}
```
For more information, see [View pull requests in an AWS CodeCommit repository](https://docs.aws.amazon.com/codecommit/latest/userguide/how-to-view-pull-request.html) in the *AWS CodeCommit User Guide*.
+  For API details, see [ListPullRequests](https://awscli.amazonaws.com/v2/documentation/api/latest/reference/codecommit/list-pull-requests.html) in *AWS CLI Command Reference*.

## list-repositories-for-approval-rule-template

<a name="codecommit_ListRepositoriesForApprovalRuleTemplate_cli_topic"></a>

The following code example shows how to use list-repositories-for-approval-rule-template.

AWS CLI
To list all repositories associated with a template
The following list-repositories-for-approval-rule-template example lists all repositories associated with the specified approval rule template.

```
aws codecommit list-repositories-for-approval-rule-template \
    --approval-rule-template-name {{2-approver-rule-for-main}}
```
Output:

```
{
    "repositoryNames": [
        "MyDemoRepo",
        "MyClonedRepo"
    ]
}
```
For more information, see [Manage Approval Rule Templates](https://docs.aws.amazon.com/codecommit/latest/userguide/how-to-manage-templates.html#list-associated-repositories) in the *AWS CodeCommit User Guide*.
+  For API details, see [ListRepositoriesForApprovalRuleTemplate](https://awscli.amazonaws.com/v2/documentation/api/latest/reference/codecommit/list-repositories-for-approval-rule-template.html) in *AWS CLI Command Reference*.

## list-repositories

<a name="codecommit_ListRepositories_cli_topic"></a>

The following code example shows how to use list-repositories.

AWS CLI
To view a list of repositories
The following list-repositories example lists all AWS CodeCommit repositories associated with the user's AWS account.

```
aws codecommit list-repositories
```
Output:

```
{
    "repositories": [
        {
            "repositoryName": "MyDemoRepo",
            "repositoryId": "a1b2c3d4-5678-90ab-cdef-EXAMPLE11111"
        },
        {
            "repositoryName": "MyOtherDemoRepo",
            "repositoryId": "a1b2c3d4-5678-90ab-cdef-EXAMPLE22222"
        }
    ]
}
```
For more information, see [View CodeCommit repository details](https://docs.aws.amazon.com/codecommit/latest/userguide/how-to-view-repository-details.html) in the *AWS CodeCommit User Guide*.
+  For API details, see [ListRepositories](https://awscli.amazonaws.com/v2/documentation/api/latest/reference/codecommit/list-repositories.html) in *AWS CLI Command Reference*.
