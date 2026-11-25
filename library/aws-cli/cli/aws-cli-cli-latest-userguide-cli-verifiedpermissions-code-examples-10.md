---
title: "Verified Permissions examples using AWS CLI: update-identity-source"
category: cli
audience: agent
tags: ["aws-cli"]
source_url: https://docs.aws.amazon.com/cli/latest/userguide/cli_verifiedpermissions_code_examples.md
last_reviewed: 2026-11-25
verified_against: "AWS CLI v2 user guide snapshot 2026-11-25"
task: "Use Verified Permissions examples using AWS CLI: update-identity-source."
relates_to:
  - by-subject/aws-cli/cli/aws-cli-cli-latest-userguide-cli-verifiedpermissions-code-examples.md
  - by-subject/aws-cli/cli/aws-cli-cli-latest-userguide-cli-verifiedpermissions-code-examples-9.md
  - by-subject/aws-cli/cli/aws-cli-cli-latest-userguide-cli-verifiedpermissions-code-examples-11.md
---

# Verified Permissions examples using AWS CLI

> Source: https://docs.aws.amazon.com/cli/latest/userguide/cli_verifiedpermissions_code_examples.md · Verified against: AWS CLI v2 user guide snapshot 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use Verified Permissions examples using AWS CLI: update-identity-source.

## update-identity-source

<a name="verifiedpermissions_UpdateIdentitySource_cli_topic"></a>

The following code example shows how to use update-identity-source.

AWS CLI
To update an identity source
The following update-identity-source example modifies the specified identity source by providing a new Cognito user pool configuration and changing the entity type returned by the identity source.

```
aws verifiedpermissions update-identity-source \
    --identity-source-id {{ISEXAMPLEabcdefg111111}} \
    --update-configuration {{file://config.txt}} \
    --principal-entity-type {{"Employee"}} \
    --policy-store-id {{PSEXAMPLEabcdefg111111}}
```
Contents of config.txt:

```
{
    "cognitoUserPoolConfiguration": {
        "userPoolArn": "arn:aws:cognito-idp:us-west-2:123456789012:userpool/us-west-2_1a2b3c4d5",
        "clientIds":["a1b2c3d4e5f6g7h8i9j0kalbmc"]
    }
}
```
Output:

```
{
    "createdDate": "2023-05-19T20:30:28.214829+00:00",
    "identitySourceId": "ISEXAMPLEabcdefg111111",
    "lastUpdatedDate": "2023-05-19T20:30:28.214829+00:00",
    "policyStoreId": "PSEXAMPLEabcdefg111111"
}
```
For more information about identity sources, see [Using Amazon Verified Permissions with identity providers](https://docs.aws.amazon.com/verifiedpermissions/latest/userguide/identity-providers.html) in the *Amazon Verified Permissions User Guide*.
+  For API details, see [UpdateIdentitySource](https://awscli.amazonaws.com/v2/documentation/api/latest/reference/verifiedpermissions/update-identity-source.html) in *AWS CLI Command Reference*.

## update-policy-store

<a name="verifiedpermissions_UpdatePolicyStore_cli_topic"></a>

The following code example shows how to use update-policy-store.

AWS CLI
To update a policy store
The following update-policy-store example modifies a policy store by changing its validation setting.

```
aws verifiedpermissions update-policy-store \
    --validation-settings {{"mode=STRICT"}} \
    --policy-store-id {{PSEXAMPLEabcdefg111111}}
```
Output:

```
{
    "arn": "arn:aws:verifiedpermissions::123456789012:policy-store/PSEXAMPLEabcdefg111111",
    "createdDate": "2023-05-16T17:41:29.103459+00:00",
    "lastUpdatedDate": "2023-05-16T17:41:29.103459+00:00",
    "policyStoreId": "PSEXAMPLEabcdefg111111"
}
```
For more information about policy stores, see [Amazon Verified Permissions policy stores](https://docs.aws.amazon.com/verifiedpermissions/latest/userguide/policy-stores.html) in the *Amazon Verified Permissions User Guide*.
+  For API details, see [UpdatePolicyStore](https://awscli.amazonaws.com/v2/documentation/api/latest/reference/verifiedpermissions/update-policy-store.html) in *AWS CLI Command Reference*.

## update-policy-template

<a name="verifiedpermissions_UpdatePolicyTemplate_cli_topic"></a>

The following code example shows how to use update-policy-template.

AWS CLI
Example 1: To update a policy template
The following update-policy-template example modifies the specified template-linked policy to replace its policy statement.

```
aws verifiedpermissions update-policy-template \
    --policy-template-id {{PTEXAMPLEabcdefg111111}} \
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
+  For API details, see [UpdatePolicyTemplate](https://awscli.amazonaws.com/v2/documentation/api/latest/reference/verifiedpermissions/update-policy-template.html) in *AWS CLI Command Reference*.
