---
title: "CodeCommit examples using AWS CLI: batch-describe-merge-conflicts (cont. 1)"
category: cli
audience: agent
tags: ["aws-cli"]
source_url: https://docs.aws.amazon.com/cli/latest/userguide/cli_codecommit_code_examples.md
last_reviewed: 2026-11-25
verified_against: "AWS CLI v2 user guide snapshot 2026-11-25"
task: "Use CodeCommit examples using AWS CLI: batch-describe-merge-conflicts (cont. 1)."
relates_to:
  - by-subject/aws-cli/cli/aws-cli-cli-latest-userguide-cli-codecommit-code-examples.md
  - by-subject/aws-cli/cli/aws-cli-cli-latest-userguide-cli-codecommit-code-examples-3.md
---

# CodeCommit examples using AWS CLI

> Source: https://docs.aws.amazon.com/cli/latest/userguide/cli_codecommit_code_examples.md · Verified against: AWS CLI v2 user guide snapshot 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use CodeCommit examples using AWS CLI: batch-describe-merge-conflicts (cont. 1).

## batch-describe-merge-conflicts (cont. 1)

```
{
    "conflicts": [
        {
            "conflictMetadata": {
                "filePath": "readme.md",
                "fileSizes": {
                    "source": 139,
                    "destination": 230,
                    "base": 85
                },
                "fileModes": {
                    "source": "NORMAL",
                    "destination": "NORMAL",
                    "base": "NORMAL"
                },
                "objectTypes": {
                    "source": "FILE",
                    "destination": "FILE",
                    "base": "FILE"
                },
                "numberOfConflicts": 1,
                "isBinaryFile": {
                    "source": false,
                    "destination": false,
                    "base": false
                },
                "contentConflict": true,
                "fileModeConflict": false,
                "objectTypeConflict": false,
                "mergeOperations": {
                    "source": "M",
                    "destination": "M"
                }
            },
            "mergeHunks": [
                {
                    "isConflict": true,
                    "source": {
                        "startLine": 0,
                        "endLine": 3,
                        "hunkContent": "VGhpcyBpEXAMPLE=="
                    },
                    "destination": {
                        "startLine": 0,
                        "endLine": 1,
                        "hunkContent": "VXNlIHRoEXAMPLE="
                    }
                }
            ]
        }
    ],
    "errors": [],
    "destinationCommitId": "86958e0aEXAMPLE",
    "sourceCommitId": "6ccd57fdEXAMPLE",
    "baseCommitId": "767b6958EXAMPLE"
}
```
For more information, see [Resolve Conflicts in a Pull Request](https://docs.aws.amazon.com/codecommit/latest/userguide/how-to-resolve-conflict-pull-request.html#batch-describe-merge-conflicts) in the *AWS CodeCommit User Guide*.

## batch-describe-merge-conflicts (cont. 2)

+  For API details, see [BatchDescribeMergeConflicts](https://awscli.amazonaws.com/v2/documentation/api/latest/reference/codecommit/batch-describe-merge-conflicts.html) in *AWS CLI Command Reference*.

## batch-disassociate-approval-rule-template-from-repositories

<a name="codecommit_BatchDisassociateApprovalRuleTemplateFromRepositories_cli_topic"></a>

The following code example shows how to use batch-disassociate-approval-rule-template-from-repositories.

AWS CLI
To disassociate an approval rule template from multiple repositories in a single operation
The following batch-disassociate-approval-rule-template-from-repositories example disassociates the specified approval rule template from repositories named MyDemoRepo and MyOtherDemoRepo.

```
aws codecommit batch-disassociate-approval-rule-template-from-repositories \
    --repository-names {{MyDemoRepo}} {{MyOtherDemoRepo}} \
    --approval-rule-template-name {{1-approval-rule-for-all-pull-requests}}
```
Output:

```
{
    "disassociatedRepositoryNames": [
        "MyDemoRepo",
        "MyOtherDemoRepo"
    ],
    "errors": []
}
```
For more information, see [Disassociate an Approval Rule Template](https://docs.aws.amazon.com/codecommit/latest/userguide/how-to-disassociate-template.html#batch-disassociate-template) in the *AWS CodeCommit User Guide*.
+  For API details, see [BatchDisassociateApprovalRuleTemplateFromRepositories](https://awscli.amazonaws.com/v2/documentation/api/latest/reference/codecommit/batch-disassociate-approval-rule-template-from-repositories.html) in *AWS CLI Command Reference*.

## batch-get-commits

<a name="codecommit_BatchGetCommits_cli_topic"></a>

The following code example shows how to use batch-get-commits.

AWS CLI
To view information about multiple commits
The following batch-get-commits example displays details about the specified commits.

```
aws codecommit batch-get-commits  \
    --repository-name {{MyDemoRepo}}  \
    --commit-ids {{317f8570EXAMPLE}} {{4c925148EXAMPLE}}
```
Output:
