---
title: "Verified Permissions examples using AWS CLI: is-authorized"
category: cli
audience: agent
tags: ["aws-cli"]
source_url: https://docs.aws.amazon.com/cli/latest/userguide/cli_verifiedpermissions_code_examples.md
last_reviewed: 2026-11-25
verified_against: "AWS CLI v2 user guide snapshot 2026-11-25"
task: "Use Verified Permissions examples using AWS CLI: is-authorized."
relates_to:
  - by-subject/aws-cli/cli/aws-cli-cli-latest-userguide-cli-verifiedpermissions-code-examples.md
  - by-subject/aws-cli/cli/aws-cli-cli-latest-userguide-cli-verifiedpermissions-code-examples-6.md
  - by-subject/aws-cli/cli/aws-cli-cli-latest-userguide-cli-verifiedpermissions-code-examples-8.md
---

# Verified Permissions examples using AWS CLI

> Source: https://docs.aws.amazon.com/cli/latest/userguide/cli_verifiedpermissions_code_examples.md · Verified against: AWS CLI v2 user guide snapshot 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use Verified Permissions examples using AWS CLI: is-authorized.

## is-authorized

<a name="verifiedpermissions_IsAuthorized_cli_topic"></a>

The following code example shows how to use is-authorized.

AWS CLI
Example 1: To request an authorization decision for a user request (allow)
The following is-authorized example requests an authorization decision for a principal of type User named Alice, who wants to perform the updatePhoto operation, on a resource of type Photo named VacationPhoto94.jpg.
The response shows that the request is allowed by one policy.

```
aws verifiedpermissions is-authorized \
    --principal {{entityType=User,entityId=alice}} \
    --action {{actionType=Action,actionId=view}} \
    --resource {{entityType=Photo,entityId=VactionPhoto94.jpg}} \
    --policy-store-id {{PSEXAMPLEabcdefg111111}}
```
Output:

```
{
    "decision": "ALLOW",
    "determiningPolicies": [
        {
            "policyId": "SPEXAMPLEabcdefg111111"
        }
    ],
    "errors": []
}
```
Example 2: To request an authorization decision for a user request (deny)
The following is-authorized example requests the same authorization decision as the previous example, except that the principal is User::"Bob". The policy store doesn't contain any policy that allows that user access to Album::"alice_folder".
The output indicates that the Deny was implicit because the list of DeterminingPolicies is empty.

```
aws verifiedpermissions is-authorized \
    --principal {{entityType=User,entityId=bob}} \
    --action {{actionType=Action,actionId=view}} \
    --resource {{entityType=Photo,entityId=VactionPhoto94.jpg}} \
    --policy-store-id {{PSEXAMPLEabcdefg111111}}
```
Output:

## is-authorized (cont. 1)

```
{
    "decision": "DENY",
    "determiningPolicies": [],
    "errors": []
}
```
For more information, see [Implementing authorization in Amazon Verified Permissions](https://docs.aws.amazon.com/verifiedpermissions/latest/userguide/authorization.html) in the *Amazon Verified Permissions User Guide*.
+  For API details, see [IsAuthorized](https://awscli.amazonaws.com/v2/documentation/api/latest/reference/verifiedpermissions/is-authorized.html) in *AWS CLI Command Reference*.

## list-identity-sources

<a name="verifiedpermissions_ListIdentitySources_cli_topic"></a>

The following code example shows how to use list-identity-sources.

AWS CLI
To list the available identity sources
The following list-identity-sources example lists all identity sources in the specified policy store.

```
aws verifiedpermissions list-identity-sources \
    --policy-store-id {{PSEXAMPLEabcdefg111111}}
```
Output:

```
{
    "identitySources": [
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
    ]
}
```
For more information about identity sources, see [Using Amazon Verified Permissions with identity providers](https://docs.aws.amazon.com/verifiedpermissions/latest/userguide/identity-providers.html) in the *Amazon Verified Permissions User Guide*.
+  For API details, see [ListIdentitySources](https://awscli.amazonaws.com/v2/documentation/api/latest/reference/verifiedpermissions/list-identity-sources.html) in *AWS CLI Command Reference*.

## list-policies

<a name="verifiedpermissions_ListPolicies_cli_topic"></a>

The following code example shows how to use list-policies.

AWS CLI
To list the available policies
The following list-policies example lists all policies in the specified policy store.

```
aws verifiedpermissions list-policies \
    --policy-store-id {{PSEXAMPLEabcdefg111111}}
```
Output:
