---
title: "AWS RAM examples using AWS CLI: associate-resource-share"
category: cli
audience: agent
tags: ["aws-cli"]
source_url: https://docs.aws.amazon.com/cli/latest/userguide/cli_ram_code_examples.md
last_reviewed: 2026-11-25
verified_against: "AWS CLI v2 user guide snapshot 2026-11-25"
task: "Use AWS RAM examples using AWS CLI: associate-resource-share."
relates_to:
  - by-subject/aws-cli/cli/aws-cli-cli-latest-userguide-cli-ram-code-examples.md
  - by-subject/aws-cli/cli/aws-cli-cli-latest-userguide-cli-ram-code-examples-3.md
---

# AWS RAM examples using AWS CLI

> Source: https://docs.aws.amazon.com/cli/latest/userguide/cli_ram_code_examples.md · Verified against: AWS CLI v2 user guide snapshot 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use AWS RAM examples using AWS CLI: associate-resource-share.

## associate-resource-share

<a name="ram_AssociateResourceShare_cli_topic"></a>

The following code example shows how to use associate-resource-share.

AWS CLI
Example 1: To associate a resource with a resource share
The following associate-resource-share example adds a license configuration to the specified resource share.

```
aws ram associate-resource-share \
    --resource-share-arn {{arn:aws:ram:us-west-2:123456789012:resource-share/a1b2c3d4-5678-90ab-cdef-EXAMPLE11111}} \
    --resource-arns {{arn:aws:license-manager:us-west-2:123456789012:license-configuration:lic-36be0485f5ae379cc74cf8e92EXAMPLE}}
```
Output:

```
{
    "resourceShareAssociations": [
        {
            "resourceShareArn": "arn:aws:ram:us-west-2:123456789012:resource-share/a1b2c3d4-5678-90ab-cdef-EXAMPLE11111",
            "associatedEntity": "arn:aws:license-manager:us-west-2:123456789012:license-configuration:lic-36be0485f5ae379cc74cf8e92EXAMPLE",
            "associationType": "RESOURCE",
            "status": "ASSOCIATING",
            "external": false
        }
    ]
}
```
For more information, see [Update a resource share in AWS RAM](https://docs.aws.amazon.com/ram/latest/userguide/working-with-sharing-update.html) in the *AWS RAM User Guide*.
Example 2: To associate a principal with a resource share
The following associate-resource-share example grants access for the specified resource share to all accounts in the specified organizational unit.

```
aws ram associate-resource-share \
    --resource-share-arn {{arn:aws:ram:us-west-2:123456789012:resource-share/a1b2c3d4-5678-90ab-cdef-EXAMPLE11111}} \
    --principals {{arn:aws:organizations::123456789012:ou/o-63bEXAMPLE/ou-46xi-rEXAMPLE}}
```
Output:

## associate-resource-share (cont. 1)

```
{
    "resourceShareAssociations": [
        {
            "status": "ASSOCIATING",
            "associationType": "PRINCIPAL",
            "associatedEntity": "arn:aws:organizations::123456789012:ou/o-63bEXAMPLE/ou-46xi-rEXAMPLE",
            "external": false,
            "resourceShareArn": "arn:aws:ram:us-west-2:123456789012:resource-share/a1b2c3d4-5678-90ab-cdef-EXAMPLE11111"
        }
    ]
}
```
For more information, see [Update a resource share in AWS RAM](https://docs.aws.amazon.com/ram/latest/userguide/working-with-sharing-update.html) in the *AWS RAM User Guide*.
+  For API details, see [AssociateResourceShare](https://awscli.amazonaws.com/v2/documentation/api/latest/reference/ram/associate-resource-share.html) in *AWS CLI Command Reference*.

## create-resource-share

<a name="ram_CreateResourceShare_cli_topic"></a>

The following code example shows how to use create-resource-share.

AWS CLI
Example 1: To create a resource share
The following create-resource-share example creates an empty resource share with the specified name. You must separately add resources, principals, and permissions to the share.

```
aws ram create-resource-share \
    --name {{MyNewResourceShare}}
```
Output:

```
{
    "resourceShare": {
        "resourceShareArn": "arn:aws:ram:us-west-2:123456789012:resource-share/a1b2c3d4-5678-90ab-cdef-EXAMPLE11111",
        "name": "MyNewResourceShare",
        "owningAccountId": "123456789012",
        "allowExternalPrincipals": true,
        "status": "ACTIVE",
        "creationTime": 1634586271.302,
        "lastUpdatedTime": 1634586271.302
    }
}
```
For more information, see [Creating a resource share in AWS RAM](https://docs.aws.amazon.com/ram/latest/userguide/working-with-sharing-create.html) in the *AWS RAM User Guide*.
Example 2: To create a resource share with AWS accounts as principals
The following create-resource-share example creates a resource share and grants access to the specified AWS account (123456789111). If the specified principals are not part of the same AWS Organization, then invitations are sent and must be accepted before access is granted.

```
aws ram create-resource-share \
    --name {{MyNewResourceShare}} \
    --principals {{123456789111}}
```
Output:
