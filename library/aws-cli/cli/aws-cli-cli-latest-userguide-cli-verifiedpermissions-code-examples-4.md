---
title: "Verified Permissions examples using AWS CLI: delete-policy-template"
category: cli
audience: agent
tags: ["aws-cli"]
source_url: https://docs.aws.amazon.com/cli/latest/userguide/cli_verifiedpermissions_code_examples.md
last_reviewed: 2026-11-25
verified_against: "AWS CLI v2 user guide snapshot 2026-11-25"
task: "Use Verified Permissions examples using AWS CLI: delete-policy-template."
relates_to:
  - by-subject/aws-cli/cli/aws-cli-cli-latest-userguide-cli-verifiedpermissions-code-examples.md
  - by-subject/aws-cli/cli/aws-cli-cli-latest-userguide-cli-verifiedpermissions-code-examples-3.md
  - by-subject/aws-cli/cli/aws-cli-cli-latest-userguide-cli-verifiedpermissions-code-examples-5.md
---

# Verified Permissions examples using AWS CLI

> Source: https://docs.aws.amazon.com/cli/latest/userguide/cli_verifiedpermissions_code_examples.md · Verified against: AWS CLI v2 user guide snapshot 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use Verified Permissions examples using AWS CLI: delete-policy-template.

## delete-policy-template

<a name="verifiedpermissions_DeletePolicyTemplate_cli_topic"></a>

The following code example shows how to use delete-policy-template.

AWS CLI
To delete a policy template
The following delete-policy-template example deletes the policy template that has the specified Id.

```
aws verifiedpermissions delete-policy-template \
    --policy-template-id {{PTEXAMPLEabcdefg111111}} \
    --policy-store-id {{PSEXAMPLEabcdefg111111}}
```
This command produces no output.
For more information about policy templates, see [Amazon Verified Permissions policy templates](https://docs.aws.amazon.com/verifiedpermissions/latest/userguide/policy-templates.html) in the *Amazon Verified Permissions User Guide*.
+  For API details, see [DeletePolicyTemplate](https://awscli.amazonaws.com/v2/documentation/api/latest/reference/verifiedpermissions/delete-policy-template.html) in *AWS CLI Command Reference*.

## delete-policy

<a name="verifiedpermissions_DeletePolicy_cli_topic"></a>

The following code example shows how to use delete-policy.

AWS CLI
To delete a static or template-linked policy
The following delete-policy example deletes the policy that has the specified Id.

```
aws verifiedpermissions delete-policy \
    --policy-id {{SPEXAMPLEabcdefg111111}} \
    --policy-store-id {{PSEXAMPLEabcdefg111111}}
```
This command produces no output.
For more information about policies, see [Amazon Verified Permissions policies](https://docs.aws.amazon.com/verifiedpermissions/latest/userguide/policies.html) in the *Amazon Verified Permissions User Guide*.
+  For API details, see [DeletePolicy](https://awscli.amazonaws.com/v2/documentation/api/latest/reference/verifiedpermissions/delete-policy.html) in *AWS CLI Command Reference*.

## get-identity-source

<a name="verifiedpermissions_GetIdentitySource_cli_topic"></a>

The following code example shows how to use get-identity-source.

AWS CLI
To retrieve details about an identity source
The following get-identity-source example displays the details for the identity source with the specified Id.

```
aws verifiedpermissions get-identity-source \
    --identity-source-id  {{ISEXAMPLEabcdefg111111}} \
    --policy-store-id {{PSEXAMPLEabcdefg111111}}
```
Output:

```
{
    "createdDate": "2023-06-12T22:27:49.150035+00:00",
    "details": {
        "clientIds": [ "a1b2c3d4e5f6g7h8i9j0kalbmc" ],
        "discoveryUrl": "https://cognito-idp.us-west-2.amazonaws.com/us-west-2_1a2b3c4d5",
        "openIdIssuer": "COGNITO",
        "userPoolArn": "arn:aws:cognito-idp:us-west-2:123456789012:userpool/us-west-2_1a2b3c4d5"
    },
    "identitySourceId": "ISEXAMPLEabcdefg111111",
    "lastUpdatedDate": "2023-06-12T22:27:49.150035+00:00",
    "policyStoreId": "PSEXAMPLEabcdefg111111",
    "principalEntityType": "User"
}
```
For more information about identity sources, see [Using Amazon Verified Permissions with identity providers](https://docs.aws.amazon.com/verifiedpermissions/latest/userguide/identity-providers.html) in the *Amazon Verified Permissions User Guide*.
+  For API details, see [GetIdentitySource](https://awscli.amazonaws.com/v2/documentation/api/latest/reference/verifiedpermissions/get-identity-source.html) in *AWS CLI Command Reference*.
