---
title: "CodeCommit examples using AWS CLI: update-pull-request-approval-state"
category: cli
audience: agent
tags: ["aws-cli"]
source_url: https://docs.aws.amazon.com/cli/latest/userguide/cli_codecommit_code_examples.md
last_reviewed: 2026-11-25
verified_against: "AWS CLI v2 user guide snapshot 2026-11-25"
task: "Use CodeCommit examples using AWS CLI: update-pull-request-approval-state."
relates_to:
  - by-subject/aws-cli/cli/aws-cli-cli-latest-userguide-cli-codecommit-code-examples.md
  - by-subject/aws-cli/cli/aws-cli-cli-latest-userguide-cli-codecommit-code-examples-31.md
  - by-subject/aws-cli/cli/aws-cli-cli-latest-userguide-cli-codecommit-code-examples-33.md
---

# CodeCommit examples using AWS CLI

> Source: https://docs.aws.amazon.com/cli/latest/userguide/cli_codecommit_code_examples.md · Verified against: AWS CLI v2 user guide snapshot 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use CodeCommit examples using AWS CLI: update-pull-request-approval-state.

## update-pull-request-approval-state

<a name="codecommit_UpdatePullRequestApprovalState_cli_topic"></a>

The following code example shows how to use update-pull-request-approval-state.

AWS CLI
To approve or revoke approval for a pull request
The following update-pull-request-approval-state example approves a pull request with the ID of 27 and a revision ID of 9f29d167EXAMPLE. If you wanted to revoke approval instead, then set the --approval-state parameter value to REVOKE.

```
aws codecommit update-pull-request-approval-state \
    --pull-request-id {{27}}  \
    --revision-id {{9f29d167EXAMPLE}}  \
    --approval-state {{"APPROVE"}}
```
This command produces no output.
For more information, see [Review a Pull Request](https://docs.aws.amazon.com/codecommit/latest/userguide/how-to-review-pull-request.html#update-pull-request-approval-state) in the *AWS CodeCommit User Guide*.
+  For API details, see [UpdatePullRequestApprovalState](https://awscli.amazonaws.com/v2/documentation/api/latest/reference/codecommit/update-pull-request-approval-state.html) in *AWS CLI Command Reference*.

## update-pull-request-description

<a name="codecommit_UpdatePullRequestDescription_cli_topic"></a>

The following code example shows how to use update-pull-request-description.

AWS CLI
To change the description of a pull request
The following update-pull-request-description example changes the description of a pull request with the ID of 47.

```
aws codecommit update-pull-request-description \
    --pull-request-id {{47}} \
    --description {{"Updated the pull request to remove unused global variable."}}
```
Output:

```
{
    "pullRequest": {
        "authorArn": "arn:aws:iam::123456789012:user/Li_Juan",
        "clientRequestToken": "",
        "creationDate": 1508530823.155,
        "description": "Updated the pull request to remove unused global variable.",
        "lastActivityDate": 1508372423.204,
        "pullRequestId": "47",
        "pullRequestStatus": "OPEN",
        "pullRequestTargets": [
            {
                "destinationCommit": "9f31c968EXAMPLE",
                "destinationReference": "refs/heads/main",
                "mergeMetadata": {
                    "isMerged": false
                },
                "repositoryName": "MyDemoRepo",
                "sourceCommit": "99132ab0EXAMPLE",
                "sourceReference": "refs/heads/variables-branch"
            }
        ],
        "title": "Consolidation of global variables"
    }
}
```
For more information, see [Update a pull request](https://docs.aws.amazon.com/codecommit/latest/userguide/how-to-update-pull-request.html) in the *AWS CodeCommit User Guide*.
+  For API details, see [UpdatePullRequestDescription](https://awscli.amazonaws.com/v2/documentation/api/latest/reference/codecommit/update-pull-request-description.html) in *AWS CLI Command Reference*.

## update-pull-request-status

<a name="codecommit_UpdatePullRequestStatus_cli_topic"></a>

The following code example shows how to use update-pull-request-status.

AWS CLI
To change the status of a pull request
The following update-pull-request-status example changes the status of a pull request with the ID of 42 to a status of CLOSED in an AWS CodeCommit repository named MyDemoRepo.

```
aws codecommit update-pull-request-status \
    --pull-request-id {{42}} \
    --pull-request-status {{CLOSED}}
```
Output:
