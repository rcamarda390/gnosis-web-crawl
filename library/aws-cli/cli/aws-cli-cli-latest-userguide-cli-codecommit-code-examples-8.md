---
title: "CodeCommit examples using AWS CLI: credential-helper"
category: cli
audience: agent
tags: ["aws-cli"]
source_url: https://docs.aws.amazon.com/cli/latest/userguide/cli_codecommit_code_examples.md
last_reviewed: 2026-11-25
verified_against: "AWS CLI v2 user guide snapshot 2026-11-25"
task: "Use CodeCommit examples using AWS CLI: credential-helper."
relates_to:
  - by-subject/aws-cli/cli/aws-cli-cli-latest-userguide-cli-codecommit-code-examples.md
  - by-subject/aws-cli/cli/aws-cli-cli-latest-userguide-cli-codecommit-code-examples-7.md
  - by-subject/aws-cli/cli/aws-cli-cli-latest-userguide-cli-codecommit-code-examples-9.md
---

# CodeCommit examples using AWS CLI

> Source: https://docs.aws.amazon.com/cli/latest/userguide/cli_codecommit_code_examples.md · Verified against: AWS CLI v2 user guide snapshot 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use CodeCommit examples using AWS CLI: credential-helper.

## credential-helper

<a name="codecommit_CredentialHelper_cli_topic"></a>

The following code example shows how to use credential-helper.

AWS CLI
To set up the credential helper included in the AWS CLI with AWS CodeCommit
The following credential-helper example configures Git to use the credential helper included in the AWS CLI with AWS CodeCommit. The credential-helper utility is not designed to be called directly from the AWS CLI. Instead it is intended to be used as a parameter with the git config command to set up your local computer. It enables Git to use HTTPS and a cryptographically signed version of your IAM user credentials or Amazon EC2 instance role whenever Git needs to authenticate with AWS to interact with CodeCommit repositories.

```
git config --global credential.helper '!aws codecommit credential-helper $@'
git config --global credential.UseHttpPath true
```
Output:

```
[credential]
    helper = !aws codecommit credential-helper $@
    UseHttpPath = true
```
For more information, see [Setting up for AWS CodeCommit](https://docs.aws.amazon.com/codecommit/latest/userguide/setting-up.html) in the *AWS CodeCommit User Guide*. Review the content carefully, and then follow the procedures in one of the following topics: [Setup steps for HTTPS connections to AWS CodeCommit repositories on Linux, macOS, or Unix with the AWS CLI credential helper](https://docs.aws.amazon.com/codecommit/latest/userguide/setting-up-https-unixes.html) or [Setup steps for HTTPS connections to AWS CodeCommit repositories on Windows with the AWS CLI credential helper](https://docs.aws.amazon.com/codecommit/latest/userguide/setting-up-https-windows.html) in the *AWS CodeCommit User Guide*.
+  For API details, see [CredentialHelper](https://awscli.amazonaws.com/v2/documentation/api/latest/reference/codecommit/credential-helper.html) in *AWS CLI Command Reference*.

## delete-approval-rule-template

<a name="codecommit_DeleteApprovalRuleTemplate_cli_topic"></a>

The following code example shows how to use delete-approval-rule-template.

AWS CLI
To delete an approval rule template
The following delete-approval-rule-template example deletes the specified approval rule template.

```
aws codecommit delete-approval-rule-template  \
    --approval-rule-template-name {{1-approver-for-all-pull-requests}}
```
Output:

```
{
    "approvalRuleTemplateId": "41de97b7-EXAMPLE"
}
```
For more information, see [Delete an Approval Rule Template](https://docs.aws.amazon.com/codecommit/latest/userguide/how-to-delete-template.html#delete-template) in the *AWS CodeCommit User Guide*.
+  For API details, see [DeleteApprovalRuleTemplate](https://awscli.amazonaws.com/v2/documentation/api/latest/reference/codecommit/delete-approval-rule-template.html) in *AWS CLI Command Reference*.

## delete-branch

<a name="codecommit_DeleteBranch_cli_topic"></a>

The following code example shows how to use delete-branch.

AWS CLI
To delete a branch
The following delete-branch example deletes a branch in an AWS CodeCommit repository.

```
aws codecommit delete-branch \
    --repository-name {{MyDemoRepo}} \
    --branch-name {{MyNewBranch}}
```
Output:

```
{
    "deletedBranch": {
        "commitId": "317f8570EXAMPLE",
        "branchName": "MyNewBranch"
    }
}
```
For more information, see [Delete a branch in AWS CodeCommit](https://docs.aws.amazon.com/codecommit/latest/userguide/how-to-delete-branch.html#how-to-delete-branch-cli) in the *AWS CodeCommit User Guide*.
+  For API details, see [DeleteBranch](https://awscli.amazonaws.com/v2/documentation/api/latest/reference/codecommit/delete-branch.html) in *AWS CLI Command Reference*.
