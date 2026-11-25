---
title: "CodeCommit examples using AWS CLI"
category: cli
audience: agent
tags: ["aws-cli"]
source_url: https://docs.aws.amazon.com/cli/latest/userguide/cli_codecommit_code_examples.md
last_reviewed: 2026-11-25
verified_against: "AWS CLI v2 user guide snapshot 2026-11-25"
task: "Use CodeCommit examples using AWS CLI."
relates_to:
  - by-subject/aws-cli/cli/aws-cli-cli-latest-userguide-cli-codecommit-code-examples-2.md
---

# CodeCommit examples using AWS CLI

> Source: https://docs.aws.amazon.com/cli/latest/userguide/cli_codecommit_code_examples.md · Verified against: AWS CLI v2 user guide snapshot 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use CodeCommit examples using AWS CLI.

The following code examples show you how to perform actions and implement common scenarios by using the AWS Command Line Interface with CodeCommit.

*Actions* are code excerpts from larger programs and must be run in context. While actions show you how to call individual service functions, you can see actions in context in their related scenarios.

Each example includes a link to the complete source code, where you can find instructions on how to set up and run the code in context.

Topics
+ Actions

## Actions

<a name="actions"></a>

## associate-approval-rule-template-with-repository

<a name="codecommit_AssociateApprovalRuleTemplateWithRepository_cli_topic"></a>

The following code example shows how to use associate-approval-rule-template-with-repository.

AWS CLI
To associate an approval rule template with a repository
The following associate-approval-rule-template-with-repository example associates the specified approval rule template with a repository named MyDemoRepo.

```
aws codecommit associate-approval-rule-template-with-repository \
    --repository-name {{MyDemoRepo}}  \
    --approval-rule-template-name {{2-approver-rule-for-main}}
```
This command produces no output.
For more information, see [Associate an Approval Rule Template with a Repository](https://docs.aws.amazon.com/codecommit/latest/userguide/how-to-associate-template.html#associate-template-repository) in the *AWS CodeCommit User Guide*.
+  For API details, see [AssociateApprovalRuleTemplateWithRepository](https://awscli.amazonaws.com/v2/documentation/api/latest/reference/codecommit/associate-approval-rule-template-with-repository.html) in *AWS CLI Command Reference*.

## batch-associate-approval-rule-template-with-repositories

<a name="codecommit_BatchAssociateApprovalRuleTemplateWithRepositories_cli_topic"></a>

The following code example shows how to use batch-associate-approval-rule-template-with-repositories.

AWS CLI
To associate an approval rule template with multiple repositories in a single operation
The following batch-associate-approval-rule-template-with-repositories example associates the specified approval rule template with repositories named MyDemoRepo and MyOtherDemoRepo.
Note: Approval rule templates are specific to the AWS Region where they are created. They can only be associated with repositories in that AWS Region.

```
aws codecommit batch-associate-approval-rule-template-with-repositories \
    --repository-names {{MyDemoRepo,}} {{MyOtherDemoRepo}}  \
    --approval-rule-template-name {{2-approver-rule-for-main}}
```
Output:

```
{
    "associatedRepositoryNames": [
        "MyDemoRepo",
        "MyOtherDemoRepo"
    ],
    "errors": []
}
```
For more information, see [Associate an Approval Rule Template with a Repository](https://docs.aws.amazon.com/codecommit/latest/userguide/how-to-associate-template.html#batch-associate-template-repositories) in the *AWS CodeCommit User Guide*.
+  For API details, see [BatchAssociateApprovalRuleTemplateWithRepositories](https://awscli.amazonaws.com/v2/documentation/api/latest/reference/codecommit/batch-associate-approval-rule-template-with-repositories.html) in *AWS CLI Command Reference*.

## batch-describe-merge-conflicts

<a name="codecommit_BatchDescribeMergeConflicts_cli_topic"></a>

The following code example shows how to use batch-describe-merge-conflicts.

AWS CLI
To get information about merge conflicts in all files or a subset of files in a merge between two commit specifiers
The following batch-describe-merge-conflicts example determines the merge conflicts for merging a source branch named feature-randomizationfeature with a destination branch named main using the THREE_WAY_MERGE strategy in a repository named MyDemoRepo.

```
aws codecommit batch-describe-merge-conflicts \
    --source-commit-specifier {{feature-randomizationfeature}} \
    --destination-commit-specifier {{main}} \
    --merge-option {{THREE_WAY_MERGE}} \
    --repository-name {{MyDemoRepo}}
```
Output:
