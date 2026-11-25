---
title: "CodeCommit examples using AWS CLI: get-commit"
category: cli
audience: agent
tags: ["aws-cli"]
source_url: https://docs.aws.amazon.com/cli/latest/userguide/cli_codecommit_code_examples.md
last_reviewed: 2026-11-25
verified_against: "AWS CLI v2 user guide snapshot 2026-11-25"
task: "Use CodeCommit examples using AWS CLI: get-commit."
relates_to:
  - by-subject/aws-cli/cli/aws-cli-cli-latest-userguide-cli-codecommit-code-examples.md
  - by-subject/aws-cli/cli/aws-cli-cli-latest-userguide-cli-codecommit-code-examples-14.md
  - by-subject/aws-cli/cli/aws-cli-cli-latest-userguide-cli-codecommit-code-examples-16.md
---

# CodeCommit examples using AWS CLI

> Source: https://docs.aws.amazon.com/cli/latest/userguide/cli_codecommit_code_examples.md · Verified against: AWS CLI v2 user guide snapshot 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use CodeCommit examples using AWS CLI: get-commit.

## get-commit

<a name="codecommit_GetCommit_cli_topic"></a>

The following code example shows how to use get-commit.

AWS CLI
To view information about a commit in a repository
The following get-commit example displays details about a commit with the system-generated ID of 7e9fd3091thisisanexamplethisisanexample1 in an AWS CodeCommit repository named MyDemoRepo.

```
aws codecommit get-commit \
    --repository-name {{MyDemoRepo}} \
    --commit-id {{7e9fd3091thisisanexamplethisisanexample1}}
```
Output:

```
{
    "commit": {
        "additionalData": "",
        "committer": {
            "date": "1484167798 -0800",
            "name": "Mary Major",
            "email": "mary_major@example.com"
        },
        "author": {
            "date": "1484167798 -0800",
            "name": "Mary Major",
            "email": "mary_major@example.com"
        },
        "treeId": "347a3408thisisanexampletreeidexample",
        "parents": [
            "7aa87a031thisisanexamplethisisanexample1"
        ],
        "message": "Fix incorrect variable name"
    }
}
```
For more information, see [View commit details in AWS CodeCommit](https://docs.aws.amazon.com/codecommit/latest/userguide/how-to-view-commit-details.html) in the *AWS CodeCommit User Guide*.
+  For API details, see [GetCommit](https://awscli.amazonaws.com/v2/documentation/api/latest/reference/codecommit/get-commit.html) in *AWS CLI Command Reference*.

## get-differences

<a name="codecommit_GetDifferences_cli_topic"></a>

The following code example shows how to use get-differences.

AWS CLI
To get information about differences for a commit specifier in a repository
The following get-differences example displays metadata information about changes between two commit specifiers (branch, tag, HEAD, or other fully qualified references, such as commit IDs) in a renamed folder in AWS CodeCommit repository named MyDemoRepo. The example includes several options that are not required, including --before-commit-specifier, --before-path, and --after-path, in order to more fully illustrate how you can use these options to limit the results. The response includes file mode permissions.

```
aws codecommit get-differences \
    --repository-name {{MyDemoRepo}} \
    --before-commit-specifier {{955bba12thisisanexamplethisisanexample}} \
    --after-commit-specifier {{14a95463thisisanexamplethisisanexample}} \
    --before-path {{tmp/example-folder}} \
    --after-path {{tmp/renamed-folder}}
```
Output:

```
{
    "differences": [
        {
            "afterBlob": {
                "path": "blob.txt",
                "blobId": "2eb4af3b1thisisanexamplethisisanexample1",
                "mode": "100644"
            },
            "changeType": "M",
            "beforeBlob": {
                "path": "blob.txt",
                "blobId": "bf7fcf281thisisanexamplethisisanexample1",
                "mode": "100644"
            }
        }
    ]
}
```
For more information, see [Compare commits in AWS CodeCommit](https://docs.aws.amazon.com/codecommit/latest/userguide/how-to-compare-commits.html) in the *AWS CodeCommit User Guide*.
+  For API details, see [GetDifferences](https://awscli.amazonaws.com/v2/documentation/api/latest/reference/codecommit/get-differences.html) in *AWS CLI Command Reference*.
