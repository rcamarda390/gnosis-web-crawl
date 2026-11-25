---
title: "CodeCommit examples using AWS CLI: create-repository"
category: cli
audience: agent
tags: ["aws-cli"]
source_url: https://docs.aws.amazon.com/cli/latest/userguide/cli_codecommit_code_examples.md
last_reviewed: 2026-11-25
verified_against: "AWS CLI v2 user guide snapshot 2026-11-25"
task: "Use CodeCommit examples using AWS CLI: create-repository."
relates_to:
  - by-subject/aws-cli/cli/aws-cli-cli-latest-userguide-cli-codecommit-code-examples.md
  - by-subject/aws-cli/cli/aws-cli-cli-latest-userguide-cli-codecommit-code-examples-6.md
  - by-subject/aws-cli/cli/aws-cli-cli-latest-userguide-cli-codecommit-code-examples-8.md
---

# CodeCommit examples using AWS CLI

> Source: https://docs.aws.amazon.com/cli/latest/userguide/cli_codecommit_code_examples.md · Verified against: AWS CLI v2 user guide snapshot 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use CodeCommit examples using AWS CLI: create-repository.

## create-repository

<a name="codecommit_CreateRepository_cli_topic"></a>

The following code example shows how to use create-repository.

AWS CLI
To create a repository
The following create-repository example creates a repository and associates it with the user's AWS account.

```
aws codecommit create-repository \
    --repository-name {{MyDemoRepo}} \
    --repository-description {{"My demonstration repository"}}
```
Output:

```
{
    "repositoryMetadata": {
        "repositoryName": "MyDemoRepo",
        "cloneUrlSsh": "ssh://git-codecommit.us-west-2.amazonaws.com/v1/repos/MyDemoRepo",
        "lastModifiedDate": 1444766838.027,
        "repositoryDescription": "My demonstration repository",
        "cloneUrlHttp": "https://git-codecommit.us-west-2.amazonaws.com/v1/repos/MyDemoRepo",
        "repositoryId": "a1b2c3d4-5678-90ab-cdef-EXAMPLE11111",
        "Arn": "arn:aws:codecommit:us-west-2:123456789012:MyDemoRepo",
        "accountId": "123456789012"
    }
}
```
For more information, see [Create an AWS CodeCommit repository](https://docs.aws.amazon.com/codecommit/latest/userguide/how-to-create-repository.html#how-to-create-repository-cli) in the *AWS CodeCommit User Guide*.
+  For API details, see [CreateRepository](https://awscli.amazonaws.com/v2/documentation/api/latest/reference/codecommit/create-repository.html) in *AWS CLI Command Reference*.

## create-unreferenced-merge-commit

<a name="codecommit_CreateUnreferencedMergeCommit_cli_topic"></a>

The following code example shows how to use create-unreferenced-merge-commit.

AWS CLI
To create an unreferenced commit that represents the result of merging two commit specifiers
The following create-unreferenced-merge-commit example creates a commit that represents the results of a merge between a source branch named bugfix-1234 with a destination branch named main using the THREE\_WAY\_MERGE strategy in a repository named MyDemoRepo.

```
aws codecommit create-unreferenced-merge-commit \
    --source-commit-specifier {{bugfix-1234}} \
    --destination-commit-specifier {{main}} \
    --merge-option {{THREE_WAY_MERGE}} \
    --repository-name {{MyDemoRepo}} \
    --author-name {{"Maria Garcia"}} \
    --email {{"maria_garcia@example.com"}} \
    --commit-message {{"Testing the results of this merge."}}
```
Output:

```
{
    "commitId": "4f178133EXAMPLE",
    "treeId": "389765daEXAMPLE"
}
```
For more information, see [Resolve Conflicts in a Pull Request](https://docs.aws.amazon.com/codecommit/latest/userguide/how-to-resolve-conflict-pull-request.html#batch-describe-merge-conflicts) in the *AWS CodeCommit User Guide*.
+  For API details, see [CreateUnreferencedMergeCommit](https://awscli.amazonaws.com/v2/documentation/api/latest/reference/codecommit/create-unreferenced-merge-commit.html) in *AWS CLI Command Reference*.
