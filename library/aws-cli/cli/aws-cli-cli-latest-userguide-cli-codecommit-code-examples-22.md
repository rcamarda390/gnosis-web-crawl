---
title: "CodeCommit examples using AWS CLI: list-tags-for-resource"
category: cli
audience: agent
tags: ["aws-cli"]
source_url: https://docs.aws.amazon.com/cli/latest/userguide/cli_codecommit_code_examples.md
last_reviewed: 2026-11-25
verified_against: "AWS CLI v2 user guide snapshot 2026-11-25"
task: "Use CodeCommit examples using AWS CLI: list-tags-for-resource."
relates_to:
  - by-subject/aws-cli/cli/aws-cli-cli-latest-userguide-cli-codecommit-code-examples.md
  - by-subject/aws-cli/cli/aws-cli-cli-latest-userguide-cli-codecommit-code-examples-21.md
  - by-subject/aws-cli/cli/aws-cli-cli-latest-userguide-cli-codecommit-code-examples-23.md
---

# CodeCommit examples using AWS CLI

> Source: https://docs.aws.amazon.com/cli/latest/userguide/cli_codecommit_code_examples.md · Verified against: AWS CLI v2 user guide snapshot 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use CodeCommit examples using AWS CLI: list-tags-for-resource.

## list-tags-for-resource

<a name="codecommit_ListTagsForResource_cli_topic"></a>

The following code example shows how to use list-tags-for-resource.

AWS CLI
To view the AWS tags for a repository
The following list-tags-for-resource example lists tag keys and tag values for the specified repository.

```
aws codecommit list-tags-for-resource \
    --resource-arn {{arn:aws:codecommit:us-west-2:123456789012:MyDemoRepo}}
```
Output:

```
{
    "tags": {
        "Status": "Secret",
        "Team": "Saanvi"
    }
}
```
For more information, see [View Tags for a Repository](https://docs.aws.amazon.com/codecommit/latest/userguide/how-to-tag-repository-list.html#how-to-tag-repository-list-cli) in the *AWS CodeCommit User Guide*.
+  For API details, see [ListTagsForResource](https://awscli.amazonaws.com/v2/documentation/api/latest/reference/codecommit/list-tags-for-resource.html) in *AWS CLI Command Reference*.

## merge-branches-by-fast-forward

<a name="codecommit_MergeBranchesByFastForward_cli_topic"></a>

The following code example shows how to use merge-branches-by-fast-forward.

AWS CLI
To merge two branches using the fast-forward merge strategy
The following merge-branches-by-fast-forward example merges the specified source branch with the specified destination branch in a repository named MyDemoRepo.

```
aws codecommit merge-branches-by-fast-forward \
    --source-commit-specifier {{bugfix-bug1234}} \
    --destination-commit-specifier {{bugfix-bug1233}} \
    --repository-name {{MyDemoRepo}}
```
Output:

```
{
    "commitId": "4f178133EXAMPLE",
    "treeId": "389765daEXAMPLE"
}
```
For more information, see [Compare and Merge Branches](https://docs.aws.amazon.com/codecommit/latest/userguide/how-to-compare-branches.html#merge-branches-by-fast-forward) in the *AWS CodeCommit User Guide*.
+  For API details, see [MergeBranchesByFastForward](https://awscli.amazonaws.com/v2/documentation/api/latest/reference/codecommit/merge-branches-by-fast-forward.html) in *AWS CLI Command Reference*.

## merge-branches-by-squash

<a name="codecommit_MergeBranchesBySquash_cli_topic"></a>

The following code example shows how to use merge-branches-by-squash.

AWS CLI
To merge two branches using the squash merge strategy
The following merge-branches-by-squash example merges the specified source branch with the specified destination branch in a repository named MyDemoRepo.

```
aws codecommit merge-branches-by-squash \
    --source-commit-specifier {{bugfix-bug1234}} \
    --destination-commit-specifier {{bugfix-bug1233}} \
    --author-name {{"Maria Garcia"}} \
    --email {{"maria_garcia@example.com"}} \
    --commit-message {{"Merging two fix branches to prepare for a general patch."}} \
    --repository-name {{MyDemoRepo}}
```
Output:

```
{
    "commitId": "4f178133EXAMPLE",
    "treeId": "389765daEXAMPLE"
}
```
For more information, see [Compare and Merge Branches](https://docs.aws.amazon.com/codecommit/latest/userguide/how-to-compare-branches.html#merge-branches-by-squash) in the *AWS CodeCommit User Guide*.
+  For API details, see [MergeBranchesBySquash](https://awscli.amazonaws.com/v2/documentation/api/latest/reference/codecommit/merge-branches-by-squash.html) in *AWS CLI Command Reference*.
