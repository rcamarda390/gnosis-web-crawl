---
title: "CodeCommit examples using AWS CLI: get-merge-options"
category: cli
audience: agent
tags: ["aws-cli"]
source_url: https://docs.aws.amazon.com/cli/latest/userguide/cli_codecommit_code_examples.md
last_reviewed: 2026-11-25
verified_against: "AWS CLI v2 user guide snapshot 2026-11-25"
task: "Use CodeCommit examples using AWS CLI: get-merge-options."
relates_to:
  - by-subject/aws-cli/cli/aws-cli-cli-latest-userguide-cli-codecommit-code-examples.md
  - by-subject/aws-cli/cli/aws-cli-cli-latest-userguide-cli-codecommit-code-examples-17.md
  - by-subject/aws-cli/cli/aws-cli-cli-latest-userguide-cli-codecommit-code-examples-19.md
---

# CodeCommit examples using AWS CLI

> Source: https://docs.aws.amazon.com/cli/latest/userguide/cli_codecommit_code_examples.md · Verified against: AWS CLI v2 user guide snapshot 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use CodeCommit examples using AWS CLI: get-merge-options.

## get-merge-options

<a name="codecommit_GetMergeOptions_cli_topic"></a>

The following code example shows how to use get-merge-options.

AWS CLI
To get information about the merge options available for merging two specified branches
The following get-merge-options example determines the merge options available for merging a source branch named bugfix-bug1234 with a destination branch named main in a repository named MyDemoRepo.

```
aws codecommit get-merge-options \
    --source-commit-specifier {{bugfix-bug1234}} \
    --destination-commit-specifier {{main}} \
    --repository-name {{MyDemoRepo}}
```
Output:

```
{
    "mergeOptions": [
        "FAST_FORWARD_MERGE",
        "SQUASH_MERGE",
        "THREE_WAY_MERGE"
    ],
    "sourceCommitId": "18059494EXAMPLE",
    "destinationCommitId": "ffd3311dEXAMPLE",
    "baseCommitId": "ffd3311dEXAMPLE"
}
```
For more information, see [Resolve Conflicts in a Pull Request](https://docs.aws.amazon.com/codecommit/latest/userguide/how-to-resolve-conflict-pull-request.html#get-merge-options) in the *AWS CodeCommit User Guide*.
+  For API details, see [GetMergeOptions](https://awscli.amazonaws.com/v2/documentation/api/latest/reference/codecommit/get-merge-options.html) in *AWS CLI Command Reference*.

## get-pull-request-approval-states

<a name="codecommit_GetPullRequestApprovalStates_cli_topic"></a>

The following code example shows how to use get-pull-request-approval-states.

AWS CLI
To view approvals on a pull request
The following get-pull-request-approval-states example returns approvals for the specified pull request.

```
aws codecommit get-pull-request-approval-states \
    --pull-request-id {{8}} \
    --revision-id {{9f29d167EXAMPLE}}
```
Output:

```
{
    "approvals": [
        {
            "userArn": "arn:aws:iam::123456789012:user/Mary_Major",
            "approvalState": "APPROVE"
        }
    ]
}
```
For more information, see [View Pull Requests](https://docs.aws.amazon.com/codecommit/latest/userguide/how-to-view-pull-request.html#get-pull-request-approval-state) in the *AWS CodeCommit User Guide*.
+  For API details, see [GetPullRequestApprovalStates](https://awscli.amazonaws.com/v2/documentation/api/latest/reference/codecommit/get-pull-request-approval-states.html) in *AWS CLI Command Reference*.

## get-pull-request-override-state

<a name="codecommit_GetPullRequestOverrideState_cli_topic"></a>

The following code example shows how to use get-pull-request-override-state.

AWS CLI
To get information about the override status of a pull request
The following get-pull-request-override-state example returns the override state for the specified pull request. In this example, the approval rules for the pull request were overridden by a user named Mary Major, so the output returns a value of true.

```
aws codecommit get-pull-request-override-state \
    --pull-request-id {{34}}  \
    --revision-id {{9f29d167EXAMPLE}}
```
Output:

```
{
    "overridden": true,
    "overrider": "arn:aws:iam::123456789012:user/Mary_Major"
}
```
For more information, see [Override Approval Rules on a Pull Request](https://docs.aws.amazon.com/codecommit/latest/userguide/how-to-override-approval-rules.html#get-override-status) in the *AWS CodeCommit User Guide*.
+  For API details, see [GetPullRequestOverrideState](https://awscli.amazonaws.com/v2/documentation/api/latest/reference/codecommit/get-pull-request-override-state.html) in *AWS CLI Command Reference*.

## get-pull-request

<a name="codecommit_GetPullRequest_cli_topic"></a>

The following code example shows how to use get-pull-request.

AWS CLI
To view details of a pull request
The following get-pull-request example displays information about a pull request with the ID of 27.

```
aws codecommit get-pull-request \
    --pull-request-id {{27}}
```
Output:
