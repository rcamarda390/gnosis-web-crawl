---
title: "CodeCommit examples using AWS CLI: delete-comment-content"
category: cli
audience: agent
tags: ["aws-cli"]
source_url: https://docs.aws.amazon.com/cli/latest/userguide/cli_codecommit_code_examples.md
last_reviewed: 2026-11-25
verified_against: "AWS CLI v2 user guide snapshot 2026-11-25"
task: "Use CodeCommit examples using AWS CLI: delete-comment-content."
relates_to:
  - by-subject/aws-cli/cli/aws-cli-cli-latest-userguide-cli-codecommit-code-examples.md
  - by-subject/aws-cli/cli/aws-cli-cli-latest-userguide-cli-codecommit-code-examples-8.md
  - by-subject/aws-cli/cli/aws-cli-cli-latest-userguide-cli-codecommit-code-examples-10.md
---

# CodeCommit examples using AWS CLI

> Source: https://docs.aws.amazon.com/cli/latest/userguide/cli_codecommit_code_examples.md · Verified against: AWS CLI v2 user guide snapshot 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use CodeCommit examples using AWS CLI: delete-comment-content.

## delete-comment-content

<a name="codecommit_DeleteCommentContent_cli_topic"></a>

The following code example shows how to use delete-comment-content.

AWS CLI
To delete the content of a comment
The following delete-comment-content example deletes the content of a comment with the system-generated ID of ff30b348EXAMPLEb9aa670f. You can only delete the content of a comment if you created the comment.

```
aws codecommit delete-comment-content \
    --comment-id {{ff30b348EXAMPLEb9aa670f}}
```
Output:

```
{
    "comment": {
        "creationDate": 1508369768.142,
        "deleted": true,
        "lastModifiedDate": 1508369842.278,
        "clientRequestToken": "123Example",
        "commentId": "ff30b348EXAMPLEb9aa670f",
        "authorArn": "arn:aws:iam::123456789012:user/Li_Juan",
        "callerReactions": [],
        "reactionCounts":
        {
            "CLAP" : 1
        }
    }
}
```
For more information, see [Comment on a commit in AWS CodeCommit](https://docs.aws.amazon.com/codecommit/latest/userguide/how-to-commit-comment.html#how-to-commit-comment-cli-commit-delete) in the *AWS CodeCommit User Guide*.
+  For API details, see [DeleteCommentContent](https://awscli.amazonaws.com/v2/documentation/api/latest/reference/codecommit/delete-comment-content.html) in *AWS CLI Command Reference*.

## delete-file

<a name="codecommit_DeleteFile_cli_topic"></a>

The following code example shows how to use delete-file.

AWS CLI
To delete a file
The following delete-file example demonstrates how to delete a file named README.md from a branch named main with a most recent commit ID of c5709475EXAMPLE in a repository named MyDemoRepo.

```
aws codecommit delete-file \
    --repository-name {{MyDemoRepo}} \
    --branch-name {{main}} \
    --file-path {{README.md}} \
    --parent-commit-id {{c5709475EXAMPLE}}
```
Output:

```
{
    "blobId":"559b44fEXAMPLE",
    "commitId":"353cf655EXAMPLE",
    "filePath":"README.md",
    "treeId":"6bc824cEXAMPLE"
}
```
For more information, see [Edit the contents of a file in an AWS CodeCommit repository](https://docs.aws.amazon.com/codecommit/latest/userguide/how-to-edit-file.html#how-to-edit-file-cli) in the *AWS CodeCommit User Guide*.
+  For API details, see [DeleteFile](https://awscli.amazonaws.com/v2/documentation/api/latest/reference/codecommit/delete-file.html) in *AWS CLI Command Reference*.

## delete-pull-request-approval-rule

<a name="codecommit_DeletePullRequestApprovalRule_cli_topic"></a>

The following code example shows how to use delete-pull-request-approval-rule.

AWS CLI
To delete an approval rule for a pull request
The following delete-pull-request-approval-rule example deletes the approval rule named My Approval Rule for the specified pull request.

```
aws codecommit delete-pull-request-approval-rule  \
    --approval-rule-name {{"My Approval Rule"}}  \
    --pull-request-id {{15}}
```
Output:

```
{
    "approvalRuleId": "077d8e8a8-EXAMPLE"
}
```
For more information, see [Edit or Delete an Approval Rule](https://docs.aws.amazon.com/codecommit/latest/userguide/how-to-edit-delete-pull-request-approval-rule.html#delete-pull-request-approval-rule) in the *AWS CodeCommit User Guide*.
+  For API details, see [DeletePullRequestApprovalRule](https://awscli.amazonaws.com/v2/documentation/api/latest/reference/codecommit/delete-pull-request-approval-rule.html) in *AWS CLI Command Reference*.

## delete-repository

<a name="codecommit_DeleteRepository_cli_topic"></a>

The following code example shows how to use delete-repository.

AWS CLI
To delete a repository
The following delete-repository example deletes an AWS CodeCommit repository.

```
aws codecommit delete-repository \
    --repository-name {{MyDemoRepo}}
```
Output:

```
{
    "repositoryId": "a1b2c3d4-5678-90ab-cdef-EXAMPLE11111"
}
```
For more information, see [Delete an AWS CodeCommit repository](https://docs.aws.amazon.com/codecommit/latest/userguide/how-to-delete-repository.html#how-to-delete-repository-cli) in the *AWS CodeCommit User Guide*.
+  For API details, see [DeleteRepository](https://awscli.amazonaws.com/v2/documentation/api/latest/reference/codecommit/delete-repository.html) in *AWS CLI Command Reference*.
