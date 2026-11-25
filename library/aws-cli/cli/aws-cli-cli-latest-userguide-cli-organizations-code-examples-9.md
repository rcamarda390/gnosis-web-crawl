---
title: "Organizations examples using AWS CLI: detach-policy"
category: cli
audience: agent
tags: ["aws-cli"]
source_url: https://docs.aws.amazon.com/cli/latest/userguide/cli_organizations_code_examples.md
last_reviewed: 2026-11-25
verified_against: "AWS CLI v2 user guide snapshot 2026-11-25"
task: "Use Organizations examples using AWS CLI: detach-policy."
relates_to:
  - by-subject/aws-cli/cli/aws-cli-cli-latest-userguide-cli-organizations-code-examples.md
  - by-subject/aws-cli/cli/aws-cli-cli-latest-userguide-cli-organizations-code-examples-8.md
  - by-subject/aws-cli/cli/aws-cli-cli-latest-userguide-cli-organizations-code-examples-10.md
---

# Organizations examples using AWS CLI

> Source: https://docs.aws.amazon.com/cli/latest/userguide/cli_organizations_code_examples.md · Verified against: AWS CLI v2 user guide snapshot 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use Organizations examples using AWS CLI: detach-policy.

## detach-policy

<a name="organizations_DetachPolicy_cli_topic"></a>

The following code example shows how to use detach-policy.

AWS CLI
To detach a policy from a root, OU, or account
The following detach-policy example detaches a policy from an OU.

```
aws organizations detach-policy \
    --target-id {{ou-examplerootid111-exampleouid111}} \
    --policy-id {{p-examplepolicyid111}}
```
This command produces no output.
For more information, see [Detaching organization policies with AWS Organizations](https://docs.aws.amazon.com/organizations/latest/userguide/orgs_policies_detach.html) in the *AWS Organizations User Guide*.
+  For API details, see [DetachPolicy](https://awscli.amazonaws.com/v2/documentation/api/latest/reference/organizations/detach-policy.html) in *AWS CLI Command Reference*.

## disable-policy-type

<a name="organizations_DisablePolicyType_cli_topic"></a>

The following code example shows how to use disable-policy-type.

AWS CLI
To disable a policy type in a root
The following disable-policy-type example disables the service control policy (SCP) policy type in a root. The output shows that the PolicyTypes response element no longer includes SERVICE_CONTROL_POLICY.

```
aws organizations disable-policy-type \
    --root-id {{r-examplerootid111}} \
    --policy-type {{SERVICE_CONTROL_POLICY}}
```
Output:

```
{
    "Root": {
        "PolicyTypes": [],
        "Name": "Root",
        "Id": "r-examplerootid111",
        "Arn": "arn:aws:organizations::123456789012:root/o-exampleorgid/r-examplerootid111"
    }
}
```
For more information, see [Disabling a policy type](https://docs.aws.amazon.com/organizations/latest/userguide/disable-policy-type.html) in the *AWS Organizations User Guide*.
+  For API details, see [DisablePolicyType](https://awscli.amazonaws.com/v2/documentation/api/latest/reference/organizations/disable-policy-type.html) in *AWS CLI Command Reference*.

## enable-all-features

<a name="organizations_EnableAllFeatures_cli_topic"></a>

The following code example shows how to use enable-all-features.

AWS CLI
To enable all features in an organization
The following enable-all-features example asks all the invited accounts in the organization to approve enabling all features in the organization. AWS Organizations sends an email to the address that is registered with every invited member account asking the owner to approve the change to all features by accepting the handshake that is sent. After all invited member accounts accept the handshake, the organization administrator can finalize the change to all features, and those with appropriate permissions can create policies and apply them to roots, OUs, and accounts.

```
aws organizations enable-all-features
```
The output is a handshake object that is sent to all invited member accounts for approval.
Output:

```
{
    "Handshake": {
        "Action": "ENABLE_ALL_FEATURES",
        "Arn": "arn:aws:organizations::123456789012:handshake/o-exampleorgid/enable_all_features/h-examplehandshakeid111",
        "ExpirationTimestamp": 1483127868.609,
        "Id": "h-examplehandshakeid111",
        "Parties": [
            {
                "Id": "o-exampleorgid",
                "Type": "ORGANIZATION"
            }
        ],
        "RequestedTimestamp": 1481831868.609,
        "Resources": [
            {
                "Type": "ORGANIZATION",
                "Value": "o-exampleorgid"
            }
        ],
        "State": "REQUESTED"
    }
}
```
For more information, see [Enabling all features for an organization with AWS Organizations](https://docs.aws.amazon.com/organizations/latest/userguide/orgs_manage_org_support-all-features.html) in the *AWS Organizations User Guide*.
+  For API details, see [EnableAllFeatures](https://awscli.amazonaws.com/v2/documentation/api/latest/reference/organizations/enable-all-features.html) in *AWS CLI Command Reference*.
