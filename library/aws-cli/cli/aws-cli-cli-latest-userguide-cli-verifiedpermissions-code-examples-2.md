---
title: "Verified Permissions examples using AWS CLI: create-policy-template"
category: cli
audience: agent
tags: ["aws-cli"]
source_url: https://docs.aws.amazon.com/cli/latest/userguide/cli_verifiedpermissions_code_examples.md
last_reviewed: 2026-11-25
verified_against: "AWS CLI v2 user guide snapshot 2026-11-25"
task: "Use Verified Permissions examples using AWS CLI: create-policy-template."
relates_to:
  - by-subject/aws-cli/cli/aws-cli-cli-latest-userguide-cli-verifiedpermissions-code-examples.md
  - by-subject/aws-cli/cli/aws-cli-cli-latest-userguide-cli-verifiedpermissions-code-examples-3.md
---

# Verified Permissions examples using AWS CLI

> Source: https://docs.aws.amazon.com/cli/latest/userguide/cli_verifiedpermissions_code_examples.md · Verified against: AWS CLI v2 user guide snapshot 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use Verified Permissions examples using AWS CLI: create-policy-template.

## create-policy-template

<a name="verifiedpermissions_CreatePolicyTemplate_cli_topic"></a>

The following code example shows how to use create-policy-template.

AWS CLI
To create a policy template
The following create-policy-template example creates a policy template with a statement that contains a placeholder for the principal.

```
aws verifiedpermissions create-policy-template \
    --statement {{file://template1.txt}} \
    --policy-store-id {{PSEXAMPLEabcdefg111111}}
```
Contents of template1.txt:

```
permit(
    principal in ?principal,
    action == Action::"view",
    resource == Photo::"VacationPhoto94.jpg"
);
```
Output:

```
{
    "createdDate": "2023-06-12T20:47:42.804511+00:00",
    "lastUpdatedDate": "2023-06-12T20:47:42.804511+00:00",
    "policyStoreId": "PSEXAMPLEabcdefg111111",
    "policyTemplateId": "PTEXAMPLEabcdefg111111"
}
```
For more information about policy templates, see [Amazon Verified Permissions policy templates](https://docs.aws.amazon.com/verifiedpermissions/latest/userguide/policy-templates.html) in the *Amazon Verified Permissions User Guide*.
+  For API details, see [CreatePolicyTemplate](https://awscli.amazonaws.com/v2/documentation/api/latest/reference/verifiedpermissions/create-policy-template.html) in *AWS CLI Command Reference*.

## create-policy

<a name="verifiedpermissions_CreatePolicy_cli_topic"></a>

The following code example shows how to use create-policy.

AWS CLI
Example 1: To create a static policy
The following create-policy example creates a static policy with a policy scope that specifies both a principal and a resource.

```
aws verifiedpermissions create-policy \
    --definition {{file://definition1.txt}} \
    --policy-store-id {{PSEXAMPLEabcdefg111111}}
```
Contents of definition1.txt:

```
{
    "static": {
        "description":  "Grant everyone of janeFriends UserGroup access to the vacationFolder Album",
        "statement": "permit(principal in UserGroup::\"janeFriends\", action, resource in Album::\"vacationFolder\" );"
    }
}
```
Output:

```
{
    "createdDate": "2023-06-12T20:33:37.382907+00:00",
    "lastUpdatedDate": "2023-06-12T20:33:37.382907+00:00",
    "policyId": "SPEXAMPLEabcdefg111111",
    "policyStoreId": "PSEXAMPLEabcdefg111111",
    "policyType": "STATIC",
    "principal": {
        "entityId": "janeFriends",
        "entityType": "UserGroup"
    },
    "resource": {
        "entityId": "vacationFolder",
        "entityType": "Album"
    }
}
```
Example 2: To create a static policy that grants access to a resource to everyone
The following create-policy example creates a static policy with a policy scope that specifies only a resource.

```
aws verifiedpermissions create-policy \
    --definition {{file://definition2.txt}} \
    --policy-store-id {{PSEXAMPLEabcdefg111111}}
```
Contents of definition2.txt:

```
{
    "static": {
        "description":  "Grant everyone access to the publicFolder Album",
        "statement": "permit(principal, action, resource in Album::\"publicFolder\");"
    }
}
```
Output:
