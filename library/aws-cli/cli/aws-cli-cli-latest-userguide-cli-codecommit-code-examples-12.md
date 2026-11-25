---
title: "CodeCommit examples using AWS CLI: get-blob"
category: cli
audience: agent
tags: ["aws-cli"]
source_url: https://docs.aws.amazon.com/cli/latest/userguide/cli_codecommit_code_examples.md
last_reviewed: 2026-11-25
verified_against: "AWS CLI v2 user guide snapshot 2026-11-25"
task: "Use CodeCommit examples using AWS CLI: get-blob."
relates_to:
  - by-subject/aws-cli/cli/aws-cli-cli-latest-userguide-cli-codecommit-code-examples.md
  - by-subject/aws-cli/cli/aws-cli-cli-latest-userguide-cli-codecommit-code-examples-11.md
  - by-subject/aws-cli/cli/aws-cli-cli-latest-userguide-cli-codecommit-code-examples-13.md
---

# CodeCommit examples using AWS CLI

> Source: https://docs.aws.amazon.com/cli/latest/userguide/cli_codecommit_code_examples.md · Verified against: AWS CLI v2 user guide snapshot 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use CodeCommit examples using AWS CLI: get-blob.

## get-blob

<a name="codecommit_GetBlob_cli_topic"></a>

The following code example shows how to use get-blob.

AWS CLI
To view information about a Git blob object
The following get-blob example retrieves information about a Git blob with the ID of '2eb4af3bEXAMPLE' in an AWS CodeCommit repository named 'MyDemoRepo'.

```
aws codecommit get-blob \
    --repository-name {{MyDemoRepo}} \
    --blob-id {{2eb4af3bEXAMPLE}}
```
Output:

```
{
    "content": "QSBCaW5hcnkgTGFyToEXAMPLE="
}
```
For more information, see [View commit details in AWS CodeCommit](https://docs.aws.amazon.com/codecommit/latest/userguide/how-to-view-commit-details.html#how-to-view-commit-details-cli-blob) in the *AWS CodeCommit User Guide*.
+  For API details, see [GetBlob](https://awscli.amazonaws.com/v2/documentation/api/latest/reference/codecommit/get-blob.html) in *AWS CLI Command Reference*.

## get-branch

<a name="codecommit_GetBranch_cli_topic"></a>

The following code example shows how to use get-branch.

AWS CLI
To get information about a branch
The following get-branch example gets information about a branch in an AWS CodeCommit repository.

```
aws codecommit get-branch \
    --repository-name {{MyDemoRepo}} \
    --branch-name {{MyNewBranch}}
```
Output:

```
{
    "branch": {
        "commitId": "317f8570EXAMPLE",
        "branchName": "MyNewBranch"
    }
}
```
For more information, see [View branch details in AWS CodeCommit](https://docs.aws.amazon.com/codecommit/latest/userguide/how-to-view-branch-details.html#how-to-view-branch-details-cli-details) in the *AWS CodeCommit User Guide*.
+  For API details, see [GetBranch](https://awscli.amazonaws.com/v2/documentation/api/latest/reference/codecommit/get-branch.html) in *AWS CLI Command Reference*.

## get-comment-reactions

<a name="codecommit_GetCommentReactions_cli_topic"></a>

The following code example shows how to use get-comment-reactions.

AWS CLI
To view emoji reactions to a comment
The following get-comment-reactions example lists all emoji reactions to a comment with the ID of abcd1234EXAMPLEb5678efgh. If the font for your shell supports displaying Emoji Version 1.0, then in the output for emoji the emoji is displayed.

```
aws codecommit get-comment-reactions \
    --comment-id {{abcd1234EXAMPLEb5678efgh}}
```
Output:

```
{
    "reactionsForComment": [
        {
            "reaction": {
                "emoji": "??",
                "shortCode": "thumbsup",
                "unicode": "U+1F44D"
            },
            "reactionUsers": [
                "arn:aws:iam::123456789012:user/Li_Juan",
                "arn:aws:iam::123456789012:user/Mary_Major",
                "arn:aws:iam::123456789012:user/Jorge_Souza"
            ]
        },
        {
            "reaction": {
                "emoji": "??",
                "shortCode": "thumbsdown",
                "unicode": "U+1F44E"
            },
            "reactionUsers": [
                "arn:aws:iam::123456789012:user/Nikhil_Jayashankar"
            ]
        },
        {
            "reaction": {
                "emoji": "??",
                "shortCode": "confused",
                "unicode": "U+1F615"
            },
            "reactionUsers": [
                "arn:aws:iam::123456789012:user/Saanvi_Sarkar"
            ]
        }
    ]
}
```
For more information, see [Comment on a commit in AWS CodeCommit](https://docs.aws.amazon.com/codecommit/latest/userguide/how-to-commit-comment.html#how-to-commit-comment-cli-commit-emoji-view) in the *AWS CodeCommit User Guide*.
+  For API details, see [GetCommentReactions](https://awscli.amazonaws.com/v2/documentation/api/latest/reference/codecommit/get-comment-reactions.html) in *AWS CLI Command Reference*.
