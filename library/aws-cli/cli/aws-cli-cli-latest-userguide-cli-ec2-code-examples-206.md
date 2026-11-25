---
title: "Amazon EC2 examples using AWS CLI: describe-vpc-classic-link"
category: cli
audience: agent
tags: ["aws-cli"]
source_url: https://docs.aws.amazon.com/cli/latest/userguide/cli_ec2_code_examples.md
last_reviewed: 2026-11-25
verified_against: "AWS CLI v2 user guide snapshot 2026-11-25"
task: "Use Amazon EC2 examples using AWS CLI: describe-vpc-classic-link."
relates_to:
  - by-subject/aws-cli/cli/aws-cli-cli-latest-userguide-cli-ec2-code-examples.md
  - by-subject/aws-cli/cli/aws-cli-cli-latest-userguide-cli-ec2-code-examples-205.md
  - by-subject/aws-cli/cli/aws-cli-cli-latest-userguide-cli-ec2-code-examples-207.md
---

# Amazon EC2 examples using AWS CLI

> Source: https://docs.aws.amazon.com/cli/latest/userguide/cli_ec2_code_examples.md · Verified against: AWS CLI v2 user guide snapshot 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use Amazon EC2 examples using AWS CLI: describe-vpc-classic-link.

## describe-vpc-classic-link

<a name="ec2_DescribeVpcClassicLink_cli_topic"></a>

The following code example shows how to use describe-vpc-classic-link.

AWS CLI
To describe the ClassicLink status of your VPCs
The following describe-vpc-classic-link example lists the ClassicLink status of vpc-88888888.

```
aws ec2 describe-vpc-classic-link \
    --vpc-ids {{vpc-88888888}}
```
Output:

```
{
    "Vpcs": [
        {
            "ClassicLinkEnabled": true,
            "VpcId": "vpc-88888888",
            "Tags": [
                {
                    "Value": "classiclinkvpc",
                    "Key": "Name"
                }
            ]
        }
    ]
}
```
The following describe-vpc-classic-link example lists only VPCs that are enabled for ClassicLink (the filter value of is-classic-link-enabled is set to true).

```
aws ec2 describe-vpc-classic-link \
    --filters {{"Name=is-classic-link-enabled,Values=true"}}
```
+  For API details, see [DescribeVpcClassicLink](https://awscli.amazonaws.com/v2/documentation/api/latest/reference/ec2/describe-vpc-classic-link.html) in *AWS CLI Command Reference*.

## describe-vpc-endpoint-associations

<a name="ec2_DescribeVpcEndpointAssociations_cli_topic"></a>

The following code example shows how to use describe-vpc-endpoint-associations.

AWS CLI
To describe VPC endpoint associations
The following describe-vpc-endpoint-associations example describes your VPC endpoint associations.

```
aws ec2 describe-vpc-endpoint-associations
```
Output:

```
{
    "VpcEndpointAssociations": [
        {
            "Id": "vpce-rsc-asc-0a810ca6ac8866bf9",
            "VpcEndpointId": "vpce-019b90d6f16d4f958",
            "AssociatedResourceAccessibility": "Accessible",
            "DnsEntry": {
                "DnsName": "vpce-019b90d6f16d4f958.rcfg-07129f3acded87625.4232ccc.vpc-lattice-rsc.us-west-2.on.aws",
                "HostedZoneId": "Z03265862FOUNWMZOKUF4"
            },
            "AssociatedResourceArn": "arn:aws:vpc-lattice:us-west-2:123456789012:resourceconfiguration/rcfg-07129f3acded87625"
        }
    ]
}
```
For more information, see [Manage VPC endpoint associations](https://docs.aws.amazon.com/vpc/latest/privatelink/resource-configuration-associations.html#resource-config-manage-ep-association) in the *AWS PrivateLink User Guide*.
+  For API details, see [DescribeVpcEndpointAssociations](https://awscli.amazonaws.com/v2/documentation/api/latest/reference/ec2/describe-vpc-endpoint-associations.html) in *AWS CLI Command Reference*.

## describe-vpc-endpoint-connection-notifications

<a name="ec2_DescribeVpcEndpointConnectionNotifications_cli_topic"></a>

The following code example shows how to use describe-vpc-endpoint-connection-notifications.

AWS CLI
To describe endpoint connection notifications
The following describe-vpc-endpoint-connection-notifications example describes all of your endpoint connection notifications.

```
aws ec2 describe-vpc-endpoint-connection-notifications
```
Output:

```
{
    "ConnectionNotificationSet": [
        {
            "ConnectionNotificationState": "Enabled",
            "ConnectionNotificationType": "Topic",
            "ConnectionEvents": [
                "Accept",
                "Reject",
                "Delete",
                "Connect"
            ],
            "ConnectionNotificationId": "vpce-nfn-04bcb952bc8af7abc",
            "ConnectionNotificationArn": "arn:aws:sns:us-west-2:123456789012:VpceNotification",
            "VpcEndpointId": "vpce-0324151a02f327123"
        }
    ]
}
```
For more information, see [Receive alerts for endpoint service events](https://docs.aws.amazon.com/vpc/latest/privatelink/create-notification-endpoint-service.html) in the *AWS PrivateLink User Guide*.
+  For API details, see [DescribeVpcEndpointConnectionNotifications](https://awscli.amazonaws.com/v2/documentation/api/latest/reference/ec2/describe-vpc-endpoint-connection-notifications.html) in *AWS CLI Command Reference*.
