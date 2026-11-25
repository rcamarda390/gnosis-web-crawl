---
title: "Route 53 Profiles examples using AWS CLI: disassociate-resource-from-profile"
category: cli
audience: agent
tags: ["aws-cli"]
source_url: https://docs.aws.amazon.com/cli/latest/userguide/cli_route53profiles_code_examples.md
last_reviewed: 2026-11-25
verified_against: "AWS CLI v2 user guide snapshot 2026-11-25"
task: "Use Route 53 Profiles examples using AWS CLI: disassociate-resource-from-profile."
relates_to:
  - by-subject/aws-cli/cli/aws-cli-cli-latest-userguide-cli-route53profiles-code-examples.md
  - by-subject/aws-cli/cli/aws-cli-cli-latest-userguide-cli-route53profiles-code-examples-2.md
  - by-subject/aws-cli/cli/aws-cli-cli-latest-userguide-cli-route53profiles-code-examples-4.md
---

# Route 53 Profiles examples using AWS CLI

> Source: https://docs.aws.amazon.com/cli/latest/userguide/cli_route53profiles_code_examples.md · Verified against: AWS CLI v2 user guide snapshot 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use Route 53 Profiles examples using AWS CLI: disassociate-resource-from-profile.

## disassociate-resource-from-profile

<a name="route53profiles_DisassociateResourceFromProfile_cli_topic"></a>

The following code example shows how to use disassociate-resource-from-profile.

AWS CLI
To disassociate a resource from Profile
The following disassociate-resource-from-profile example disassociates a DNS Firewall rule group from a Profile.

```
aws route53profiles disassociate-resource-from-profile \
    --profile-id {{rp-4987774726example}} \
    --resource-arn {{arn:aws:route53resolver:us-west-2:123456789012:firewall-rule-group/rslvr-frg-cfe7f72example}}
```
Output:

```
{
    "ProfileResourceAssociation": {
        "CreationTime": 1710851216.613,
        "Id": "rpr-001913120a7example",
        "ModificationTime": 1710852624.36,
        "Name": "test-resource-association",
        "OwnerId": "123456789012",
        "ProfileId": "rp-4987774726example",
        "ResourceArn": "arn:aws:route53resolver:us-west-2:123456789012:firewall-rule-group/rslvr-frg-cfe7f72example",
        "ResourceProperties": "{\"priority\":105}",
        "ResourceType": "FIREWALL_RULE_GROUP",
        "Status": "DELETING",
        "StatusMessage": "Deleting the Profile to DNS Firewall rule group association"
    }
}
```
For more information, see [Disassociating a resource from an Amazon Route 53 Profile](https://docs.aws.amazon.com/Route53/latest/DeveloperGuide/profiles-disassociate-resources.html) in the *Amazon Route 53 Developer Guide*.
+  For API details, see [DisassociateResourceFromProfile](https://awscli.amazonaws.com/v2/documentation/api/latest/reference/route53profiles/disassociate-resource-from-profile.html) in *AWS CLI Command Reference*.

## get-profile-association

<a name="route53profiles_GetProfileAssociation_cli_topic"></a>

The following code example shows how to use get-profile-association.

AWS CLI
To get information about a Profile association
The following get-profile-association example returns information about the specified Profile association.

```
aws route53profiles get-profile-association \
    --profile-association-id {{rpassoc-489ce212fexample}}
```
Output:

```
{
    "ProfileAssociation": {
        "CreationTime": 1709338817.148,
        "Id": "rrpassoc-489ce212fexample",
        "ModificationTime": 1709338974.772,
        "Name": "test-association",
        "OwnerId": "123456789012",
        "ProfileId": "rp-4987774726example",
        "ResourceId": "vpc-0af3b96b3example",
        "Status": "COMPLETE",
        "StatusMessage": "Created Profile Association"
    }
}
```
For more information, see [Viewing VPCs associated to an Amazon Route 53 Profile](https://docs.aws.amazon.com/Route53/latest/DeveloperGuide/profiles-vpcs-editing.html) in the *Amazon Route 53 Developer Guide*.
+  For API details, see [GetProfileAssociation](https://awscli.amazonaws.com/v2/documentation/api/latest/reference/route53profiles/get-profile-association.html) in *AWS CLI Command Reference*.
