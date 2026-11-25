---
title: "Route 53 Profiles examples using AWS CLI: update-profile-resource-association"
category: cli
audience: agent
tags: ["aws-cli"]
source_url: https://docs.aws.amazon.com/cli/latest/userguide/cli_route53profiles_code_examples.md
last_reviewed: 2026-11-25
verified_against: "AWS CLI v2 user guide snapshot 2026-11-25"
task: "Use Route 53 Profiles examples using AWS CLI: update-profile-resource-association."
relates_to:
  - by-subject/aws-cli/cli/aws-cli-cli-latest-userguide-cli-route53profiles-code-examples.md
  - by-subject/aws-cli/cli/aws-cli-cli-latest-userguide-cli-route53profiles-code-examples-5.md
---

# Route 53 Profiles examples using AWS CLI

> Source: https://docs.aws.amazon.com/cli/latest/userguide/cli_route53profiles_code_examples.md · Verified against: AWS CLI v2 user guide snapshot 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use Route 53 Profiles examples using AWS CLI: update-profile-resource-association.

## update-profile-resource-association

<a name="route53profiles_UpdateProfileResourceAssociation_cli_topic"></a>

The following code example shows how to use update-profile-resource-association.

AWS CLI
To update a resource associated to a Profile
The following update-profile-resource-association example updates a priority of a DNS Firewall rule group that is associated to the Profile.

```
aws route53profiles update-profile-resource-association \
    --profile-resource-association-id {{rpr-001913120a7example}} \
    --resource-properties "{\"priority\": 105}"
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
        "Status": "UPDATING",
        "StatusMessage": "Updating the Profile to DNS Firewall rule group association"
    }
}
```
For more information, see [Viewing and updating Route 53 resources associated to an Amazon Route 53 Profile](https://docs.aws.amazon.com/Route53/latest/DeveloperGuide/profiles-resources-editing.html) in the *Amazon Route 53 Developer Guide*.
+  For API details, see [UpdateProfileResourceAssociation](https://awscli.amazonaws.com/v2/documentation/api/latest/reference/route53profiles/update-profile-resource-association.html) in *AWS CLI Command Reference*.
