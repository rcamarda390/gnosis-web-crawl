---
title: "CodeCommit examples using AWS CLI: merge-pull-request-by-squash"
category: cli
audience: agent
tags: ["aws-cli"]
source_url: https://docs.aws.amazon.com/cli/latest/userguide/cli_codecommit_code_examples.md
last_reviewed: 2026-11-25
verified_against: "AWS CLI v2 user guide snapshot 2026-11-25"
task: "Use CodeCommit examples using AWS CLI: merge-pull-request-by-squash."
relates_to:
  - by-subject/aws-cli/cli/aws-cli-cli-latest-userguide-cli-codecommit-code-examples.md
  - by-subject/aws-cli/cli/aws-cli-cli-latest-userguide-cli-codecommit-code-examples-23.md
  - by-subject/aws-cli/cli/aws-cli-cli-latest-userguide-cli-codecommit-code-examples-25.md
---

# CodeCommit examples using AWS CLI

> Source: https://docs.aws.amazon.com/cli/latest/userguide/cli_codecommit_code_examples.md · Verified against: AWS CLI v2 user guide snapshot 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use CodeCommit examples using AWS CLI: merge-pull-request-by-squash.

## merge-pull-request-by-squash

<a name="codecommit_MergePullRequestBySquash_cli_topic"></a>

The following code example shows how to use merge-pull-request-by-squash.

AWS CLI
To merge a pull request using the squash merge strategy
The following merge-pull-request-by-squash example merges and closes the specified pull request using the conflict resolution strategy of ACCEPT\_SOURCE in a repository named MyDemoRepo.

```
aws codecommit merge-pull-request-by-squash \
    --pull-request-id {{47}} \
    --source-commit-id {{99132ab0EXAMPLE}} \
    --repository-name {{MyDemoRepo}} \
    --conflict-detail-level {{LINE_LEVEL}} \
    --conflict-resolution-strategy {{ACCEPT_SOURCE}} \
    --author-name {{"Jorge Souza"}} \
    --email {{"jorge_souza@example.com"}} \
    --commit-message {{"Merging pull request 47 by squash and accepting source in merge conflicts"}}
```
Output:

## merge-pull-request-by-squash (cont. 1)

```
{
    "pullRequest": {
        "approvalRules": [
            {
                "approvalRuleContent": "{\"Version\": \"2018-11-08\",\"DestinationReferences\": [\"refs/heads/main\"],\"Statements\": [{\"Type\": \"Approvers\",\"NumberOfApprovalsNeeded\": 2,\"ApprovalPoolMembers\": [\"arn:aws:sts::123456789012:assumed-role/CodeCommitReview/*\"]}]}",
                "approvalRuleId": "dd8b17fe-EXAMPLE",
                "approvalRuleName": "2-approver-rule-for-main",
                "creationDate": 1571356106.936,
                "lastModifiedDate": 571356106.936,
                "lastModifiedUser": "arn:aws:iam::123456789012:user/Mary_Major",
                "originApprovalRuleTemplate": {
                    "approvalRuleTemplateId": "dd8b17fe-EXAMPLE",
                    "approvalRuleTemplateName": "2-approver-rule-for-main"
                },
                "ruleContentSha256": "4711b576EXAMPLE"
            }
        ],
        "authorArn": "arn:aws:iam::123456789012:user/Li_Juan",
        "clientRequestToken": "",
        "creationDate": 1508530823.142,
        "description": "Review the latest changes and updates to the global variables",
        "lastActivityDate": 1508887223.155,
        "pullRequestId": "47",
        "pullRequestStatus": "CLOSED",
        "pullRequestTargets": [
            {
                "destinationCommit": "9f31c968EXAMPLE",
                "destinationReference": "refs/heads/main",
                "mergeMetadata": {
                    "isMerged": true,
                    "mergedBy": "arn:aws:iam::123456789012:user/Mary_Major"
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

## merge-pull-request-by-squash (cont. 2)

For more information, see [Merge a Pull Request](https://docs.aws.amazon.com/codecommit/latest/userguide/how-to-merge-pull-request.html#merge-pull-request-by-squash) in the *AWS CodeCommit User Guide*.
+  For API details, see [MergePullRequestBySquash](https://awscli.amazonaws.com/v2/documentation/api/latest/reference/codecommit/merge-pull-request-by-squash.html) in *AWS CLI Command Reference*.

## merge-pull-request-by-three-way

<a name="codecommit_MergePullRequestByThreeWay_cli_topic"></a>

The following code example shows how to use merge-pull-request-by-three-way.

AWS CLI
To merge a pull request using the three-way merge strategy
The following merge-pull-request-by-three-way example merges and closes the specified pull request using the default options for conflict detail and conflict resolution strategy in a repository named MyDemoRepo.

```
aws codecommit merge-pull-request-by-three-way \
    --pull-request-id {{47}} \
    --source-commit-id {{99132ab0EXAMPLE}} \
    --repository-name {{MyDemoRepo}} \
    --author-name {{"Maria Garcia"}} \
    --email {{"maria_garcia@example.com"}} \
    --commit-message {{"Merging pull request 47 by three-way with default options"}}
```
Output:
