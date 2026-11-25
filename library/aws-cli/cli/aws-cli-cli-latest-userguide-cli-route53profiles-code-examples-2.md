---
title: "Route 53 Profiles examples using AWS CLI: create-profile"
category: cli
audience: agent
tags: ["aws-cli"]
source_url: https://docs.aws.amazon.com/cli/latest/userguide/cli_route53profiles_code_examples.md
last_reviewed: 2026-11-25
verified_against: "AWS CLI v2 user guide snapshot 2026-11-25"
task: "Use Route 53 Profiles examples using AWS CLI: create-profile."
relates_to:
  - by-subject/aws-cli/cli/aws-cli-cli-latest-userguide-cli-route53profiles-code-examples.md
  - by-subject/aws-cli/cli/aws-cli-cli-latest-userguide-cli-route53profiles-code-examples-3.md
---

# Route 53 Profiles examples using AWS CLI

> Source: https://docs.aws.amazon.com/cli/latest/userguide/cli_route53profiles_code_examples.md · Verified against: AWS CLI v2 user guide snapshot 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use Route 53 Profiles examples using AWS CLI: create-profile.

## create-profile

<a name="route53profiles_CreateProfile_cli_topic"></a>

The following code example shows how to use create-profile.

AWS CLI
To create a Profile
The following create-profile example creates a Profile.

```
aws route53profiles create-profile \
    --name {{test}}
```
Output:

```
{
    "Profile": {
        "Arn": "arn:aws:route53profiles:us-west-2:123456789012:profile/rp-6ffe47d5example",
        "ClientToken": "a1b2c3d4-5678-90ab-cdef-EXAMPLE11111",
        "CreationTime": 1710850903.578,
        "Id": "rp-6ffe47d5example",
        "ModificationTime": 1710850903.578,
        "Name": "test",
        "OwnerId": "123456789012",
        "ShareStatus": "NOT_SHARED",
        "Status": "COMPLETE",
        "StatusMessage": "Created Profile"
    }
}
```
For more information, see [Creating Route 53 Profiles](https://docs.aws.amazon.com/Route53/latest/DeveloperGuide/profile-create.html) in the *Amazon Route 53 Developer Guide*.
+  For API details, see [CreateProfile](https://awscli.amazonaws.com/v2/documentation/api/latest/reference/route53profiles/create-profile.html) in *AWS CLI Command Reference*.

## delete-profile

<a name="route53profiles_DeleteProfile_cli_topic"></a>

The following code example shows how to use delete-profile.

AWS CLI
To delete a Profile
The following delete-profile example deletes a Profile.

```
aws route53profiles delete-profile \
    --profile-id {{rp-6ffe47d5example}}
```
Output:

```
{
    "Profile": {
        "Arn": "arn:aws:route53profiles:us-west-2:123456789012:profile/rp-6ffe47d5example",
        "ClientToken": "a1b2c3d4-5678-90ab-cdef-EXAMPLE11111",
        "CreationTime": 1710850903.578,
        "Id": "rp-6ffe47d5example",
        "ModificationTime": 1710850903.578,
        "Name": "test",
        "OwnerId": "123456789012",
        "ShareStatus": "NOT_SHARED",
        "Status": "DELETED",
        "StatusMessage": "Deleted Profile"
    }
}
```
For more information, see [Viewing and updating Amazon Route 53 Profiles](https://docs.aws.amazon.com/Route53/latest/DeveloperGuide/profiles-editing.html) in the *Amazon Route 53 Developer Guide*.
+  For API details, see [DeleteProfile](https://awscli.amazonaws.com/v2/documentation/api/latest/reference/route53profiles/delete-profile.html) in *AWS CLI Command Reference*.

## disassociate-profile

<a name="route53profiles_DisassociateProfile_cli_topic"></a>

The following code example shows how to use disassociate-profile.

AWS CLI
To disassociate a Profile
The following disassociate-profile example disassociates a Profile from a VPC.

```
aws route53profiles disassociate-profile \
    --profile-id {{rp-4987774726example}} \
    --resource-id {{vpc-0af3b96b3example}}
```
Output:

```
{
    "ProfileAssociation": {
        "CreationTime": 1710851336.527,
        "Id": "rpassoc-489ce212fexample",
        "ModificationTime": 1710851401.362,
        "Name": "test-association",
        "OwnerId": "123456789012",
        "ProfileId": "rp-4987774726example",
        "ResourceId": "vpc-0af3b96b3example",
        "Status": "DELETING",
        "StatusMessage": "Deleting Profile Association"
    }
}
```
For more information, see [Viewing VPCs associated to an Amazon Route 53 Profile](https://docs.aws.amazon.com/Route53/latest/DeveloperGuide/profiles-vpcs-editing.html) in the *Amazon Route 53 Developer Guide*.
+  For API details, see [DisassociateProfile](https://awscli.amazonaws.com/v2/documentation/api/latest/reference/route53profiles/disassociate-profile.html) in *AWS CLI Command Reference*.
