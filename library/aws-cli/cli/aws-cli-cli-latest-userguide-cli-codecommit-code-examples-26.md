---
title: "CodeCommit examples using AWS CLI: post-comment-for-compared-commit"
category: cli
audience: agent
tags: ["aws-cli"]
source_url: https://docs.aws.amazon.com/cli/latest/userguide/cli_codecommit_code_examples.md
last_reviewed: 2026-11-25
verified_against: "AWS CLI v2 user guide snapshot 2026-11-25"
task: "Use CodeCommit examples using AWS CLI: post-comment-for-compared-commit."
relates_to:
  - by-subject/aws-cli/cli/aws-cli-cli-latest-userguide-cli-codecommit-code-examples.md
  - by-subject/aws-cli/cli/aws-cli-cli-latest-userguide-cli-codecommit-code-examples-25.md
  - by-subject/aws-cli/cli/aws-cli-cli-latest-userguide-cli-codecommit-code-examples-27.md
---

# CodeCommit examples using AWS CLI

> Source: https://docs.aws.amazon.com/cli/latest/userguide/cli_codecommit_code_examples.md · Verified against: AWS CLI v2 user guide snapshot 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use CodeCommit examples using AWS CLI: post-comment-for-compared-commit.

## post-comment-for-compared-commit

<a name="codecommit_PostCommentForComparedCommit_cli_topic"></a>

The following code example shows how to use post-comment-for-compared-commit.

AWS CLI
To create a comment on a commit
The following post-comment-for-compared-commit example adds the comment "Can you add a test case for this?" on the change to the cl_sample.js file in the comparison between two commits in a repository named MyDemoRepo.

```
aws codecommit post-comment-for-compared-commit \
    --repository-name {{MyDemoRepo}} \
    --before-commit-id {{317f8570EXAMPLE}} \
    --after-commit-id {{5d036259EXAMPLE}} \
    --client-request-token {{123Example}} \
    --content {{"Can you add a test case for this?"}} \
    --location {{filePath=cl_sample.js,filePosition=1232,relativeFileVersion=AFTER}}
```
Output:

```
{
    "afterBlobId": "1f330709EXAMPLE",
    "afterCommitId": "317f8570EXAMPLE",
    "beforeBlobId": "80906a4cEXAMPLE",
    "beforeCommitId": "6e147360EXAMPLE",
    "comment": {
        "authorArn": "arn:aws:iam::123456789012:user/Li_Juan",
        "clientRequestToken": "",
        "commentId": "553b509bEXAMPLE56198325",
        "content": "Can you add a test case for this?",
        "creationDate": 1508369612.203,
        "deleted": false,
        "inReplyTo": "abc123-EXAMPLE",
        "lastModifiedDate": 1508369612.203,
        "callerReactions": [],
        "reactionCounts": {}
    },
    "location": {
        "filePath": "cl_sample.js",
        "filePosition": 1232,
        "relativeFileVersion": "AFTER"
    },
    "repositoryName": "MyDemoRepo"
}
```
For more information, see [Comment on a commit in AWS CodeCommit](https://docs.aws.amazon.com/codecommit/latest/userguide/how-to-commit-comment.html) in the *AWS CodeCommit User Guide*.
+  For API details, see [PostCommentForComparedCommit](https://awscli.amazonaws.com/v2/documentation/api/latest/reference/codecommit/post-comment-for-compared-commit.html) in *AWS CLI Command Reference*.

## post-comment-for-pull-request

<a name="codecommit_PostCommentForPullRequest_cli_topic"></a>

The following code example shows how to use post-comment-for-pull-request.

AWS CLI
To add a comment to a pull request
The following post-comment-for-pull-request example adds the comment "These don't appear to be used anywhere. Can we remove them?" on the change to the ahs_count.py file in a pull request with the ID of 47 in a repository named MyDemoRepo.

```
aws codecommit post-comment-for-pull-request \
    --pull-request-id {{"47"}} \
    --repository-name {{MyDemoRepo}} \
    --before-commit-id {{317f8570EXAMPLE}} \
    --after-commit-id {{5d036259EXAMPLE}} \
    --client-request-token {{123Example}} \
    --content {{"These don't appear to be used anywhere. Can we remove them?"}} \
    --location {{filePath=ahs_count.py,filePosition=367,relativeFileVersion=AFTER}}
```
Output:

## post-comment-for-pull-request (cont. 1)

```
{
    "afterBlobId": "1f330709EXAMPLE",
    "afterCommitId": "5d036259EXAMPLE",
    "beforeBlobId": "80906a4cEXAMPLE",
    "beforeCommitId": "317f8570EXAMPLE",
    "comment": {
        "authorArn": "arn:aws:iam::123456789012:user/Saanvi_Sarkar",
        "clientRequestToken": "123Example",
        "commentId": "abcd1234EXAMPLEb5678efgh",
        "content": "These don't appear to be used anywhere. Can we remove them?",
        "creationDate": 1508369622.123,
        "deleted": false,
        "lastModifiedDate": 1508369622.123,
        "callerReactions": [],
        "reactionCounts": {}
    },
    "location": {
        "filePath": "ahs_count.py",
        "filePosition": 367,
        "relativeFileVersion": "AFTER"
    },
    "repositoryName": "MyDemoRepo",
    "pullRequestId": "47"
}
```
For more information, see [Review a pull request](https://docs.aws.amazon.com/codecommit/latest/userguide/how-to-review-pull-request.html) in the *AWS CodeCommit User Guide*.
+  For API details, see [PostCommentForPullRequest](https://awscli.amazonaws.com/v2/documentation/api/latest/reference/codecommit/post-comment-for-pull-request.html) in *AWS CLI Command Reference*.
