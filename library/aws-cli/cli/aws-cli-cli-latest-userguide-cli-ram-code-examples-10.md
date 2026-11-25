---
title: "AWS RAM examples using AWS CLI: list-resources"
category: cli
audience: agent
tags: ["aws-cli"]
source_url: https://docs.aws.amazon.com/cli/latest/userguide/cli_ram_code_examples.md
last_reviewed: 2026-11-25
verified_against: "AWS CLI v2 user guide snapshot 2026-11-25"
task: "Use AWS RAM examples using AWS CLI: list-resources."
relates_to:
  - by-subject/aws-cli/cli/aws-cli-cli-latest-userguide-cli-ram-code-examples.md
  - by-subject/aws-cli/cli/aws-cli-cli-latest-userguide-cli-ram-code-examples-9.md
  - by-subject/aws-cli/cli/aws-cli-cli-latest-userguide-cli-ram-code-examples-11.md
---

# AWS RAM examples using AWS CLI

> Source: https://docs.aws.amazon.com/cli/latest/userguide/cli_ram_code_examples.md · Verified against: AWS CLI v2 user guide snapshot 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use AWS RAM examples using AWS CLI: list-resources.

## list-resources

<a name="ram_ListResources_cli_topic"></a>

The following code example shows how to use list-resources.

AWS CLI
To list the resources associated with a resource share
The following list-resources example lists all resources in the specified resource share that are of the specified resource type.

```
aws ram list-resources \
    --resource-type {{ec2:Subnet}} \
    --resource-owner {{SELF}} \
    --resource-share-arns {{arn:aws:ram:us-west-2:123456789012:resource-share/a1b2c3d4-5678-90ab-cdef-EXAMPLE11111}}
```
Output:

```
{
    "resources": [
        {
            "arn": "aarn:aws:ec2:us-west-2:123456789012:subnet/subnet-0250c25a1f4e15235",
            "type": "ec2:Subnet",
            "resourceShareArn": "arn:aws:ram:us-west-2:123456789012:resource-share/a1b2c3d4-5678-90ab-cdef-EXAMPLE11111",
            "creationTime": 1565301545.023,
            "lastUpdatedTime": 1565301545.947
        }
    ]
}
```
For more information, see [Viewing your shared resources in AWS RAM](https://docs.aws.amazon.com/ram/latest/userguide/working-with-sharing-view-sr.html) in the *AWS RAM User Guide*.
+  For API details, see [ListResources](https://awscli.amazonaws.com/v2/documentation/api/latest/reference/ram/list-resources.html) in *AWS CLI Command Reference*.

## promote-resource-share-created-from-policy

<a name="ram_PromoteResourceShareCreatedFromPolicy_cli_topic"></a>

The following code example shows how to use promote-resource-share-created-from-policy.

AWS CLI
To promote a resource-policy based resource share to full functionality in AWS RAM
The following promote-resource-share-created-from-policy example takes a resource share that you created implicitly by attaching a resource-based policy, and converts it to be fully functional with the AWS RAM console and its CLI and API operations.

```
aws ram promote-resource-share-created-from-policy \
    --resource-share-arn {{arn:aws:ram:us-west-2:123456789012:resource-share/a1b2c3d4-5678-90ab-cdef-EXAMPLE11111}}
```
Output:

```
{
    "returnValue": true
}
```
For more information, see [What about cross-account access with resource-based policies?](https://docs.aws.amazon.com/ram/latest/userguide/what-is.html#what-is-about-res-pol-sharing) in the *AWS RAM User Guide*.
+  For API details, see [PromoteResourceShareCreatedFromPolicy](https://awscli.amazonaws.com/v2/documentation/api/latest/reference/ram/promote-resource-share-created-from-policy.html) in *AWS CLI Command Reference*.

## reject-resource-share-invitation

<a name="ram_RejectResourceShareInvitation_cli_topic"></a>

The following code example shows how to use reject-resource-share-invitation.

AWS CLI
To reject a resource share invitation
The following reject-resource-share-invitation example rejects the specified resource share invitation.

```
aws ram reject-resource-share-invitation \
    --resource-share-invitation-arn {{arn:aws:ram:us-west-2:123456789111:resource-share-invitation/a1b2c3d4-5678-90ab-cdef-EXAMPLE11111}}
```
Output:

```
{
    "resourceShareInvitation": {
        "resourceShareInvitationArn": "arn:aws:ram:us-west-2:123456789111:resource-share-invitation/a1b2c3d4-5678-90ab-cdef-EXAMPLE11111",
        "resourceShareName": "project-resource-share",
        "resourceShareArn": "arn:aws:ram:us-west-2:123456789111:resource-share/a1b2c3d4-5678-90ab-cdef-EXAMPLE22222",
        "senderAccountId": "123456789111",
        "receiverAccountId": "123456789222",
        "invitationTimestamp": 1565319592.463,
        "status": "REJECTED"
    }
}
```
For more information, see [Accepting and rejecting resource share invitations](https://docs.aws.amazon.com/ram/latest/userguide/working-with-shared-invitations.html) in the *AWS RAM User Guide*.
+  For API details, see [RejectResourceShareInvitation](https://awscli.amazonaws.com/v2/documentation/api/latest/reference/ram/reject-resource-share-invitation.html) in *AWS CLI Command Reference*.
