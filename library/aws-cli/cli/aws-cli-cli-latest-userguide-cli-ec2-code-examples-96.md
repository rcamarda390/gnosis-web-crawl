---
title: "Amazon EC2 examples using AWS CLI: delete-verified-access-instance"
category: cli
audience: agent
tags: ["aws-cli"]
source_url: https://docs.aws.amazon.com/cli/latest/userguide/cli_ec2_code_examples.md
last_reviewed: 2026-11-25
verified_against: "AWS CLI v2 user guide snapshot 2026-11-25"
task: "Use Amazon EC2 examples using AWS CLI: delete-verified-access-instance."
relates_to:
  - by-subject/aws-cli/cli/aws-cli-cli-latest-userguide-cli-ec2-code-examples.md
  - by-subject/aws-cli/cli/aws-cli-cli-latest-userguide-cli-ec2-code-examples-95.md
  - by-subject/aws-cli/cli/aws-cli-cli-latest-userguide-cli-ec2-code-examples-97.md
---

# Amazon EC2 examples using AWS CLI

> Source: https://docs.aws.amazon.com/cli/latest/userguide/cli_ec2_code_examples.md · Verified against: AWS CLI v2 user guide snapshot 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use Amazon EC2 examples using AWS CLI: delete-verified-access-instance.

## delete-verified-access-instance

<a name="ec2_DeleteVerifiedAccessInstance_cli_topic"></a>

The following code example shows how to use delete-verified-access-instance.

AWS CLI
To delete a Verified Access instance
The following delete-verified-access-instance example deletes the specified Verified Access instance.

```
aws ec2 delete-verified-access-instance \
    --verified-access-instance-id {{vai-0ce000c0b7643abea}}
```
Output:

```
{
    "VerifiedAccessInstance": {
        "VerifiedAccessInstanceId": "vai-0ce000c0b7643abea",
        "Description": "Testing Verified Access",
        "VerifiedAccessTrustProviders": [],
        "CreationTime": "2023-08-25T18:27:56",
        "LastUpdatedTime": "2023-08-26T01:00:18"
    }
}
```
For more information, see [Verified Access instances](https://docs.aws.amazon.com/verified-access/latest/ug/verified-access-instances.html) in the *AWS Verified Access User Guide*.
+  For API details, see [DeleteVerifiedAccessInstance](https://awscli.amazonaws.com/v2/documentation/api/latest/reference/ec2/delete-verified-access-instance.html) in *AWS CLI Command Reference*.

## delete-verified-access-trust-provider

<a name="ec2_DeleteVerifiedAccessTrustProvider_cli_topic"></a>

The following code example shows how to use delete-verified-access-trust-provider.

AWS CLI
To delete a Verified Access trust provider
The following delete-verified-access-trust-provider example deletes the specified Verified Access trust provider.

```
aws ec2 delete-verified-access-trust-provider \
    --verified-access-trust-provider-id {{vatp-0bb32de759a3e19e7}}
```
Output:

```
{
    "VerifiedAccessTrustProvider": {
        "VerifiedAccessTrustProviderId": "vatp-0bb32de759a3e19e7",
        "Description": "Testing Verified Access",
        "TrustProviderType": "user",
        "UserTrustProviderType": "iam-identity-center",
        "PolicyReferenceName": "idc",
        "CreationTime": "2023-08-25T18:40:36",
        "LastUpdatedTime": "2023-08-25T18:40:36"
    }
}
```
For more information, see [Trust providers for Verified Access](https://docs.aws.amazon.com/verified-access/latest/ug/trust-providers.html) in the *AWS Verified Access User Guide*.
+  For API details, see [DeleteVerifiedAccessTrustProvider](https://awscli.amazonaws.com/v2/documentation/api/latest/reference/ec2/delete-verified-access-trust-provider.html) in *AWS CLI Command Reference*.

## delete-volume

<a name="ec2_DeleteVolume_cli_topic"></a>

The following code example shows how to use delete-volume.

AWS CLI
To delete a volume
The following delete-volume example deletes an available volume with the volume ID of vol-049df61146c4d7901.

```
aws ec2 delete-volume \
    --volume-id {{vol-049df61146c4d7901}}
```
This command produces no output.
For more information, see [Delete an Amazon EBS volume](https://docs.aws.amazon.com/ebs/latest/userguide/ebs-deleting-volume.html) in the *Amazon EBS User Guide*.
+  For API details, see [DeleteVolume](https://awscli.amazonaws.com/v2/documentation/api/latest/reference/ec2/delete-volume.html) in *AWS CLI Command Reference*.

## delete-vpc-endpoint-connection-notifications

<a name="ec2_DeleteVpcEndpointConnectionNotifications_cli_topic"></a>

The following code example shows how to use delete-vpc-endpoint-connection-notifications.

AWS CLI
To delete an endpoint connection notification
The following delete-vpc-endpoint-connection-notifications example deletes the specified endpoint connection notification.

```
aws ec2 delete-vpc-endpoint-connection-notifications \
    --connection-notification-ids {{vpce-nfn-008776de7e03f5abc}}
```
Output:

```
{
    "Unsuccessful": []
}
```
For more information, see [Receive alerts for endpoint service events](https://docs.aws.amazon.com/vpc/latest/privatelink/create-notification-endpoint-service.html) in the *AWS PrivateLink User Guide*.
+  For API details, see [DeleteVpcEndpointConnectionNotifications](https://awscli.amazonaws.com/v2/documentation/api/latest/reference/ec2/delete-vpc-endpoint-connection-notifications.html) in *AWS CLI Command Reference*.
