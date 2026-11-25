---
title: "Route 53 Profiles examples using AWS CLI: get-profile-resource-association"
category: cli
audience: agent
tags: ["aws-cli"]
source_url: https://docs.aws.amazon.com/cli/latest/userguide/cli_route53profiles_code_examples.md
last_reviewed: 2026-11-25
verified_against: "AWS CLI v2 user guide snapshot 2026-11-25"
task: "Use Route 53 Profiles examples using AWS CLI: get-profile-resource-association."
relates_to:
  - by-subject/aws-cli/cli/aws-cli-cli-latest-userguide-cli-route53profiles-code-examples.md
  - by-subject/aws-cli/cli/aws-cli-cli-latest-userguide-cli-route53profiles-code-examples-3.md
  - by-subject/aws-cli/cli/aws-cli-cli-latest-userguide-cli-route53profiles-code-examples-5.md
---

# Route 53 Profiles examples using AWS CLI

> Source: https://docs.aws.amazon.com/cli/latest/userguide/cli_route53profiles_code_examples.md · Verified against: AWS CLI v2 user guide snapshot 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use Route 53 Profiles examples using AWS CLI: get-profile-resource-association.

## get-profile-resource-association

<a name="route53profiles_GetProfileResourceAssociation_cli_topic"></a>

The following code example shows how to use get-profile-resource-association.

AWS CLI
To get information about a resource associated to a Profile
The following get-profile-resource-association example returns information about the specified resource association to a Profile.

```
aws route53profiles get-profile-resource-association \
    --profile-resource-association-id {{rpr-001913120a7example}}
```
Output:

```
{
    "ProfileResourceAssociation": {
        "CreationTime": 1710851216.613,
        "Id": "rpr-001913120a7example",
        "ModificationTime": 1710852303.798,
        "Name": "test-resource-association",
        "OwnerId": "123456789012",
        "ProfileId": "rp-4987774726example",
        "ResourceArn": "arn:aws:route53resolver:us-west-2:123456789012:firewall-rule-group/rslvr-frg-cfe7f72example",
        "ResourceProperties": "{\"priority\":105}",
        "ResourceType": "FIREWALL_RULE_GROUP",
        "Status": "COMPLETE",
        "StatusMessage": "Completed creation of Profile to DNS Firewall rule group association"
    }
}
```
For more information, see [Viewing and updating Route 53 resources associated to an Amazon Route 53 Profile](https://docs.aws.amazon.com/Route53/latest/DeveloperGuide/profiles-resources-editing.html) in the *Amazon Route 53 Developer Guide*.
+  For API details, see [GetProfileResourceAssociation](https://awscli.amazonaws.com/v2/documentation/api/latest/reference/route53profiles/get-profile-resource-association.html) in *AWS CLI Command Reference*.

## get-profile

<a name="route53profiles_GetProfile_cli_topic"></a>

The following code example shows how to use get-profile.

AWS CLI
To get information about a Profile
The following get-profile example returns information about the specified Profile.

```
aws route53profiles get-profile \
    --profile-id {{rp-4987774726example}}
```
Output:

```
{
    "Profile": {
        "Arn": "arn:aws:route53profiles:us-west-2:123456789012:profile/rp-4987774726example",
        "ClientToken": "a1b2c3d4-5678-90ab-cdef-EXAMPLE11111",
        "CreationTime": 1710851044.288,
        "Id": "rp-4987774726example",
        "ModificationTime": 1710851044.288,
        "Name": "test",
        "OwnerId": "123456789012",
        "ShareStatus": "NOT_SHARED",
        "Status": "COMPLETE",
        "StatusMessage": "Created Profile"
    }
}
```
For more information, see [Viewing and updating Amazon Route 53 Profiles](https://docs.aws.amazon.com/Route53/latest/DeveloperGuide/profiles-editing.html) in the *Amazon Route 53 Developer Guide*.
+  For API details, see [GetProfile](https://awscli.amazonaws.com/v2/documentation/api/latest/reference/route53profiles/get-profile.html) in *AWS CLI Command Reference*.

## list-profile-associations

<a name="route53profiles_ListProfileAssociations_cli_topic"></a>

The following code example shows how to use list-profile-associations.

AWS CLI
To list Profile associations
The following list-profile-associations example lists the Profile associations in your AWS account.

```
aws route53profiles list-profile-associations
```
Output:

```
{
    "ProfileAssociations": [
        {
            "CreationTime": 1709338817.148,
            "Id": "rpassoc-489ce212fexample",
            "ModificationTime": 1709338974.772,
            "Name": "test-association",
            "OwnerId": "123456789012",
            "ProfileId": "rp-4987774726example",
            "ResourceId": "vpc-0af3b96b3example",
            "Status": "COMPLETE",
            "StatusMessage": "Created Profile Association"
        }
    ]
}
```
For more information, see [Viewing VPCs associated to an Amazon Route 53 Profile](https://docs.aws.amazon.com/Route53/latest/DeveloperGuide/profiles-vpcs-editing.html) in the *Amazon Route 53 Developer Guide*.
+  For API details, see [ListProfileAssociations](https://awscli.amazonaws.com/v2/documentation/api/latest/reference/route53profiles/list-profile-associations.html) in *AWS CLI Command Reference*.
