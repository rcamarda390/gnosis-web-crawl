---
title: "Route 53 Profiles examples using AWS CLI: list-profile-resource-associations"
category: cli
audience: agent
tags: ["aws-cli"]
source_url: https://docs.aws.amazon.com/cli/latest/userguide/cli_route53profiles_code_examples.md
last_reviewed: 2026-11-25
verified_against: "AWS CLI v2 user guide snapshot 2026-11-25"
task: "Use Route 53 Profiles examples using AWS CLI: list-profile-resource-associations."
relates_to:
  - by-subject/aws-cli/cli/aws-cli-cli-latest-userguide-cli-route53profiles-code-examples.md
  - by-subject/aws-cli/cli/aws-cli-cli-latest-userguide-cli-route53profiles-code-examples-4.md
  - by-subject/aws-cli/cli/aws-cli-cli-latest-userguide-cli-route53profiles-code-examples-6.md
---

# Route 53 Profiles examples using AWS CLI

> Source: https://docs.aws.amazon.com/cli/latest/userguide/cli_route53profiles_code_examples.md · Verified against: AWS CLI v2 user guide snapshot 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use Route 53 Profiles examples using AWS CLI: list-profile-resource-associations.

## list-profile-resource-associations

<a name="route53profiles_ListProfileResourceAssociations_cli_topic"></a>

The following code example shows how to use list-profile-resource-associations.

AWS CLI
To list Profile resource associations
The following list-profile-resource-associations example lists the Profile resource associations for the specified Profile.

```
aws route53profiles list-profile-resource-associations \
    --profile-id {{rp-4987774726example}}
```
Output:

```
{
    "ProfileResourceAssociations": [
        {
            "CreationTime": 1710851216.613,
            "Id": "rpr-001913120a7example",
            "ModificationTime": 1710851216.613,
            "Name": "test-resource-association",
            "OwnerId": "123456789012",
            "ProfileId": "rp-4987774726example",
            "ResourceArn": "arn:aws:route53resolver:us-west-2:123456789012:firewall-rule-group/rslvr-frg-cfe7f72example",
            "ResourceProperties": "{\"priority\":102}",
            "ResourceType": "FIREWALL_RULE_GROUP",
            "Status": "COMPLETE",
            "StatusMessage": "Completed creation of Profile to DNS Firewall rule group association"
        }
    ]
}
```
For more information, see [Viewing and updating Route 53 resources associated to an Amazon Route 53 Profile](https://docs.aws.amazon.com/Route53/latest/DeveloperGuide/profiles-resources-editing.html) in the *Amazon Route 53 Developer Guide*.
+  For API details, see [ListProfileResourceAssociations](https://awscli.amazonaws.com/v2/documentation/api/latest/reference/route53profiles/list-profile-resource-associations.html) in *AWS CLI Command Reference*.

## list-profiles

<a name="route53profiles_ListProfiles_cli_topic"></a>

The following code example shows how to use list-profiles.

AWS CLI
To list Profiles
The following list-profiles example lists the Profiles in your AWS account and displays additional information about them.

```
aws route53profiles list-profiles
```
Output:

```
{
    "ProfileSummaries": [
        {
            "Arn": "arn:aws:route53profiles:us-west-2:123456789012:profile/rp-4987774726example",
            "Id": "rp-4987774726example",
            "Name": "test",
            "ShareStatus": "NOT_SHARED"
        }
    ]
}
```
For more information, see [Viewing and updating Amazon Route 53 Profiles](https://docs.aws.amazon.com/Route53/latest/DeveloperGuide/profiles-editing.html) in the *Amazon Route 53 Developer Guide*.
+  For API details, see [ListProfiles](https://awscli.amazonaws.com/v2/documentation/api/latest/reference/route53profiles/list-profiles.html) in *AWS CLI Command Reference*.

## list-tags-for-resource

<a name="route53profiles_ListTagsForResource_cli_topic"></a>

The following code example shows how to use list-tags-for-resource.

AWS CLI
To list tags for a resource
The following list-tags-for-resource example lists tags for the specified resource.

```
aws route53profiles list-tags-for-resource \
    --resource-arn {{arn:aws:route53profiles:us-west-2:123456789012:profile/rp-4987774726example}}
```
Output:

```
{
    "Tags": {
        "my-key-2": "my-value-2",
        "my-key-1": "my-value-1"
    }
}
```
For more information, see [Tagging Amazon Route 53 resources](https://docs.aws.amazon.com/Route53/latest/DeveloperGuide/tagging-resources.html) in the *Amazon Route 53 Developer Guide*.
+  For API details, see [ListTagsForResource](https://awscli.amazonaws.com/v2/documentation/api/latest/reference/route53profiles/list-tags-for-resource.html) in *AWS CLI Command Reference*.
