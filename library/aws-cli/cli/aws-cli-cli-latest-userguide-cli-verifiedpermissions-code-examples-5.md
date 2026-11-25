---
title: "Verified Permissions examples using AWS CLI: get-policy-store"
category: cli
audience: agent
tags: ["aws-cli"]
source_url: https://docs.aws.amazon.com/cli/latest/userguide/cli_verifiedpermissions_code_examples.md
last_reviewed: 2026-11-25
verified_against: "AWS CLI v2 user guide snapshot 2026-11-25"
task: "Use Verified Permissions examples using AWS CLI: get-policy-store."
relates_to:
  - by-subject/aws-cli/cli/aws-cli-cli-latest-userguide-cli-verifiedpermissions-code-examples.md
  - by-subject/aws-cli/cli/aws-cli-cli-latest-userguide-cli-verifiedpermissions-code-examples-4.md
  - by-subject/aws-cli/cli/aws-cli-cli-latest-userguide-cli-verifiedpermissions-code-examples-6.md
---

# Verified Permissions examples using AWS CLI

> Source: https://docs.aws.amazon.com/cli/latest/userguide/cli_verifiedpermissions_code_examples.md · Verified against: AWS CLI v2 user guide snapshot 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use Verified Permissions examples using AWS CLI: get-policy-store.

## get-policy-store

<a name="verifiedpermissions_GetPolicyStore_cli_topic"></a>

The following code example shows how to use get-policy-store.

AWS CLI
To retrieve details about a policy store
The following get-policy-store example displays the details for the policy store with the specified Id.

```
aws verifiedpermissions get-policy-store \
    --policy-store-id {{PSEXAMPLEabcdefg111111}}
```
Output:

```
{
    "arn": "arn:aws:verifiedpermissions::123456789012:policy-store/PSEXAMPLEabcdefg111111",
    "createdDate": "2023-06-05T20:16:46.225598+00:00",
    "lastUpdatedDate": "2023-06-08T20:40:23.173691+00:00",
    "policyStoreId": "PSEXAMPLEabcdefg111111",
    "validationSettings": { "mode": "OFF" }
}
```
For more information about policy stores, see [Amazon Verified Permissions policy stores](https://docs.aws.amazon.com/verifiedpermissions/latest/userguide/policy-stores.html) in the *Amazon Verified Permissions User Guide*.
+  For API details, see [GetPolicyStore](https://awscli.amazonaws.com/v2/documentation/api/latest/reference/verifiedpermissions/get-policy-store.html) in *AWS CLI Command Reference*.

## get-policy-template

<a name="verifiedpermissions_GetPolicyTemplate_cli_topic"></a>

The following code example shows how to use get-policy-template.

AWS CLI
To retrieve details about a policy template
The following get-policy-template example displays the details for the policy template with the specified ID.

```
aws verifiedpermissions get-policy-template \
    --policy-template-id  {{PTEXAMPLEabcdefg111111}} \
    --policy-store-id {{PSEXAMPLEabcdefg111111}}
```
Output:

```
{
    "createdDate": "2023-06-12T20:47:42.804511+00:00",
    "lastUpdatedDate": "2023-06-12T20:47:42.804511+00:00",
    "policyStoreId": "PSEXAMPLEabcdefg111111",
    "policyTemplateId": "PTEXAMPLEabcdefg111111",
    "statement": "permit(\n    principal in ?principal,\n    action == Action::\"view\",\n    resource == Photo::\"VacationPhoto94.jpg\"\n);"
}
```
For more information about policy templates, see [Amazon Verified Permissions policy templates](https://docs.aws.amazon.com/verifiedpermissions/latest/userguide/policy-templates.html) in the *Amazon Verified Permissions User Guide*.
+  For API details, see [GetPolicyTemplate](https://awscli.amazonaws.com/v2/documentation/api/latest/reference/verifiedpermissions/get-policy-template.html) in *AWS CLI Command Reference*.

## get-policy

<a name="verifiedpermissions_GetPolicy_cli_topic"></a>

The following code example shows how to use get-policy.

AWS CLI
To retrieve details about a policy
The following get-policy example displays the details for the policy with the specified ID.

```
aws verifiedpermissions get-policy \
    --policy-id {{PSEXAMPLEabcdefg111111}} \
    --policy-store-id {{PSEXAMPLEabcdefg111111}}
```
Output:

```
{
    "createdDate": "2023-06-12T20:33:37.382907+00:00",
    "definition": {
        "static": {
            "description": "Grant everyone of janeFriends UserGroup access to the vacationFolder Album",
            "statement": "permit(principal in UserGroup::\"janeFriends\", action, resource in Album::\"vacationFolder\" );"
        }
    },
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
For more information about policies, see [Amazon Verified Permissions policies](https://docs.aws.amazon.com/verifiedpermissions/latest/userguide/policies.html) in the *Amazon Verified Permissions User Guide*.
+  For API details, see [GetPolicy](https://awscli.amazonaws.com/v2/documentation/api/latest/reference/verifiedpermissions/get-policy.html) in *AWS CLI Command Reference*.
