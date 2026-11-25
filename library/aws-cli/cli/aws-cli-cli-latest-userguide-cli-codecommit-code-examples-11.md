---
title: "CodeCommit examples using AWS CLI: disassociate-approval-rule-template-from-repository"
category: cli
audience: agent
tags: ["aws-cli"]
source_url: https://docs.aws.amazon.com/cli/latest/userguide/cli_codecommit_code_examples.md
last_reviewed: 2026-11-25
verified_against: "AWS CLI v2 user guide snapshot 2026-11-25"
task: "Use CodeCommit examples using AWS CLI: disassociate-approval-rule-template-from-repository."
relates_to:
  - by-subject/aws-cli/cli/aws-cli-cli-latest-userguide-cli-codecommit-code-examples.md
  - by-subject/aws-cli/cli/aws-cli-cli-latest-userguide-cli-codecommit-code-examples-10.md
  - by-subject/aws-cli/cli/aws-cli-cli-latest-userguide-cli-codecommit-code-examples-12.md
---

# CodeCommit examples using AWS CLI

> Source: https://docs.aws.amazon.com/cli/latest/userguide/cli_codecommit_code_examples.md · Verified against: AWS CLI v2 user guide snapshot 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use CodeCommit examples using AWS CLI: disassociate-approval-rule-template-from-repository.

## disassociate-approval-rule-template-from-repository

<a name="codecommit_DisassociateApprovalRuleTemplateFromRepository_cli_topic"></a>

The following code example shows how to use disassociate-approval-rule-template-from-repository.

AWS CLI
To disassociate an approval rule template from a repository
The following disassociate-approval-rule-template-from-repository example disassociates the specified approval rule template from a repository named MyDemoRepo.

```
aws codecommit disassociate-approval-rule-template-from-repository \
    --repository-name {{MyDemoRepo}}  \
    --approval-rule-template-name {{1-approver-rule-for-all-pull-requests}}
```
This command produces no output.
For more information, see [Disassociate an Approval Rule Template](https://docs.aws.amazon.com/codecommit/latest/userguide/how-to-disassociate-template.html#disassociate-template) in the *AWS CodeCommit User Guide*.
+  For API details, see [DisassociateApprovalRuleTemplateFromRepository](https://awscli.amazonaws.com/v2/documentation/api/latest/reference/codecommit/disassociate-approval-rule-template-from-repository.html) in *AWS CLI Command Reference*.

## evaluate-pull-request-approval-rules

<a name="codecommit_EvaluatePullRequestApprovalRules_cli_topic"></a>

The following code example shows how to use evaluate-pull-request-approval-rules.

AWS CLI
To evaluate whether a pull request has all of its approval rules satisfied
The following evaluate-pull-request-approval-rules example evaluates the state of approval rules on the specified pull request. In this example, an approval rule has not been satisfied for the pull request, so the output of the command shows an approved value of false.

```
aws codecommit evaluate-pull-request-approval-rules \
    --pull-request-id {{27}}  \
    --revision-id {{9f29d167EXAMPLE}}
```
Output:

```
{
    "evaluation": {
        "approved": false,
        "approvalRulesNotSatisfied": [
            "Require two approved approvers"
        ],
        "overridden": false,
        "approvalRulesSatisfied": []
    }
}
```
For more information, see [Merge a Pull Request](https://docs.aws.amazon.com/codecommit/latest/userguide/how-to-merge-pull-request.html#evaluate-pull-request-approval-rules) in the *AWS CodeCommit User Guide*.
+  For API details, see [EvaluatePullRequestApprovalRules](https://awscli.amazonaws.com/v2/documentation/api/latest/reference/codecommit/evaluate-pull-request-approval-rules.html) in *AWS CLI Command Reference*.

## get-approval-rule-template

<a name="codecommit_GetApprovalRuleTemplate_cli_topic"></a>

The following code example shows how to use get-approval-rule-template.

AWS CLI
To get the content of an approval rule template
The following get-approval-rule-template example gets the content of an approval rule template named 1-approver-rule-for-all-pull-requests.

```
aws codecommit get-approval-rule-template \
    --approval-rule-template-name {{1-approver-rule-for-all-pull-requests}}
```
Output:

```
{
    "approvalRuleTemplate": {
        "approvalRuleTemplateContent": "{\"Version\": \"2018-11-08\",\"Statements\": [{\"Type\": \"Approvers\",\"NumberOfApprovalsNeeded\": 1,\"ApprovalPoolMembers\": [\"arn:aws:sts::123456789012:assumed-role/CodeCommitReview/*\"]}]}",
        "ruleContentSha256": "621181bbEXAMPLE",
        "lastModifiedDate": 1571356106.936,
        "creationDate": 1571356106.936,
        "approvalRuleTemplateName": "1-approver-rule-for-all-pull-requests",
        "lastModifiedUser": "arn:aws:iam::123456789012:user/Li_Juan",
        "approvalRuleTemplateId": "a29abb15-EXAMPLE",
        "approvalRuleTemplateDescription": "All pull requests must be approved by one developer on the team."
    }
}
```
For more information, see [Manage Approval Rule Templates](https://docs.aws.amazon.com/codecommit/latest/userguide/how-to-manage-templates.html#get-template) in the *AWS CodeCommit User Guide*.
+  For API details, see [GetApprovalRuleTemplate](https://awscli.amazonaws.com/v2/documentation/api/latest/reference/codecommit/get-approval-rule-template.html) in *AWS CLI Command Reference*.
