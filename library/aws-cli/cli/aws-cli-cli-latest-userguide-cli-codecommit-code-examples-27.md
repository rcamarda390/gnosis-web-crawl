---
title: "CodeCommit examples using AWS CLI: post-comment-reply"
category: cli
audience: agent
tags: ["aws-cli"]
source_url: https://docs.aws.amazon.com/cli/latest/userguide/cli_codecommit_code_examples.md
last_reviewed: 2026-11-25
verified_against: "AWS CLI v2 user guide snapshot 2026-11-25"
task: "Use CodeCommit examples using AWS CLI: post-comment-reply."
relates_to:
  - by-subject/aws-cli/cli/aws-cli-cli-latest-userguide-cli-codecommit-code-examples.md
  - by-subject/aws-cli/cli/aws-cli-cli-latest-userguide-cli-codecommit-code-examples-26.md
  - by-subject/aws-cli/cli/aws-cli-cli-latest-userguide-cli-codecommit-code-examples-28.md
---

# CodeCommit examples using AWS CLI

> Source: https://docs.aws.amazon.com/cli/latest/userguide/cli_codecommit_code_examples.md · Verified against: AWS CLI v2 user guide snapshot 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use CodeCommit examples using AWS CLI: post-comment-reply.

## post-comment-reply

<a name="codecommit_PostCommentReply_cli_topic"></a>

The following code example shows how to use post-comment-reply.

AWS CLI
To reply to a comment on a commit or in a pull request
The following post-comment-reply example adds the reply "Good catch. I'll remove them." to the comment with the system-generated ID of abcd1234EXAMPLEb5678efgh.

```
aws codecommit post-comment-reply \
    --in-reply-to {{abcd1234EXAMPLEb5678efgh}} \
    --content {{"Good catch. I'll remove them."}} \
    --client-request-token {{123Example}}
```
Output:

```
{
    "comment": {
        "authorArn": "arn:aws:iam::123456789012:user/Li_Juan",
        "clientRequestToken": "123Example",
        "commentId": "442b498bEXAMPLE5756813",
        "content": "Good catch. I'll remove them.",
        "creationDate": 1508369829.136,
        "deleted": false,
        "inReplyTo": "abcd1234EXAMPLEb5678efgh",
        "lastModifiedDate": 150836912.221,
        "callerReactions": [],
        "reactionCounts": {}
    }
}
```
For more information, see [Comment on a commit in AWS CodeCommit](https://docs.aws.amazon.com/codecommit/latest/userguide/how-to-commit-comment.html) in the *AWS CodeCommit User Guide*.
+  For API details, see [PostCommentReply](https://awscli.amazonaws.com/v2/documentation/api/latest/reference/codecommit/post-comment-reply.html) in *AWS CLI Command Reference*.

## put-comment-reaction

<a name="codecommit_PutCommentReaction_cli_topic"></a>

The following code example shows how to use put-comment-reaction.

AWS CLI
To reply to a comment on a commit with an emoji
The following put-comment-reaction example replies to a comment with the ID of abcd1234EXAMPLEb5678efgh with an emoji reaction value of :thumbsup:.

```
aws codecommit put-comment-reaction \
    --comment-id {{abcd1234EXAMPLEb5678efgh}} \
    --reaction-value {{:thumbsup:}}
```
This command produces no output.
For more information, see [Comment on a commit in AWS CodeCommit](https://docs.aws.amazon.com/codecommit/latest/userguide/how-to-commit-comment.html#how-to-commit-comment-cli-commit-reply-emoji) in the *AWS CodeCommit User Guide*.
+  For API details, see [PutCommentReaction](https://awscli.amazonaws.com/v2/documentation/api/latest/reference/codecommit/put-comment-reaction.html) in *AWS CLI Command Reference*.

## put-file

<a name="codecommit_PutFile_cli_topic"></a>

The following code example shows how to use put-file.

AWS CLI
To add a file to a repository
The following put-file example adds a file named 'ExampleSolution.py' to a repository named 'MyDemoRepo' to a branch named 'feature-randomizationfeature' whose most recent commit has an ID of '4c925148EXAMPLE'.

```
aws codecommit put-file \
    --repository-name {{MyDemoRepo}} \
    --branch-name {{feature-randomizationfeature}} \
    --file-content {{fileb://MyDirectory/ExampleSolution.py}} \
    --file-path {{/solutions/ExampleSolution.py}} \
    --parent-commit-id {{4c925148EXAMPLE}} \
    --name {{"Maria Garcia"}} \
    --email {{"maria_garcia@example.com"}} \
    --commit-message {{"I added a third randomization routine."}}
```
Output:

```
{
    "blobId": "2eb4af3bEXAMPLE",
    "commitId": "317f8570EXAMPLE",
    "treeId": "347a3408EXAMPLE"
}
```
For more information, see [Create or add a file to an AWS CodeCommit repository](https://docs.aws.amazon.com/codecommit/latest/userguide/how-to-create-file.html) in the *AWS CodeCommit User Guide*.
+  For API details, see [PutFile](https://awscli.amazonaws.com/v2/documentation/api/latest/reference/codecommit/put-file.html) in *AWS CLI Command Reference*.
