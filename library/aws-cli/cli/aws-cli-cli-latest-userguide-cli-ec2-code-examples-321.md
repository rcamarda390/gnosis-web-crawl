---
title: "Amazon EC2 examples using AWS CLI: start-vpc-endpoint-service-private-dns-verification"
category: cli
audience: agent
tags: ["aws-cli"]
source_url: https://docs.aws.amazon.com/cli/latest/userguide/cli_ec2_code_examples.md
last_reviewed: 2026-11-25
verified_against: "AWS CLI v2 user guide snapshot 2026-11-25"
task: "Use Amazon EC2 examples using AWS CLI: start-vpc-endpoint-service-private-dns-verification."
relates_to:
  - by-subject/aws-cli/cli/aws-cli-cli-latest-userguide-cli-ec2-code-examples.md
  - by-subject/aws-cli/cli/aws-cli-cli-latest-userguide-cli-ec2-code-examples-320.md
  - by-subject/aws-cli/cli/aws-cli-cli-latest-userguide-cli-ec2-code-examples-322.md
---

# Amazon EC2 examples using AWS CLI

> Source: https://docs.aws.amazon.com/cli/latest/userguide/cli_ec2_code_examples.md · Verified against: AWS CLI v2 user guide snapshot 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use Amazon EC2 examples using AWS CLI: start-vpc-endpoint-service-private-dns-verification.

## start-vpc-endpoint-service-private-dns-verification

<a name="ec2_StartVpcEndpointServicePrivateDnsVerification_cli_topic"></a>

The following code example shows how to use start-vpc-endpoint-service-private-dns-verification.

AWS CLI
To initiate the DNS verification process
The following start-vpc-endpoint-service-private-dns-verification example initiates the DNS verification process for the specified endpoint service.

```
aws ec2 start-vpc-endpoint-service-private-dns-verification \
    --service-id {{vpce-svc-071afff70666e61e0}}
```
This command produces no output.
For more information, see [Manage DNS names](https://docs.aws.amazon.com/vpc/latest/privatelink/manage-dns-names.html) in the *AWS PrivateLink User Guide*.
+  For API details, see [StartVpcEndpointServicePrivateDnsVerification](https://awscli.amazonaws.com/v2/documentation/api/latest/reference/ec2/start-vpc-endpoint-service-private-dns-verification.html) in *AWS CLI Command Reference*.

## stop-instances

<a name="ec2_StopInstances_cli_topic"></a>

The following code example shows how to use stop-instances.

AWS CLI
Example 1: To stop an Amazon EC2 instance
The following stop-instances example stops the specified Amazon EBS-backed instance.

```
aws ec2 stop-instances \
    --instance-ids {{i-1234567890abcdef0}}
```
Output:

```
{
    "StoppingInstances": [
        {
            "InstanceId": "i-1234567890abcdef0",
            "CurrentState": {
                "Code": 64,
                "Name": "stopping"
            },
            "PreviousState": {
                "Code": 16,
                "Name": "running"
            }
        }
    ]
}
```
For more information, see [Stop and Start Your Instance](https://docs.aws.amazon.com/AWSEC2/latest/UserGuide/Stop_Start.html) in the *Amazon Elastic Compute Cloud User Guide*.
Example 2: To hibernate an Amazon EC2 instance
The following stop-instances example hibernates Amazon EBS-backed instance if the instance is enabled for hibernation and meets the hibernation prerequisites. After the instance is put into hibernation the instance is stopped.

```
aws ec2 stop-instances \
    --instance-ids {{i-1234567890abcdef0}} \
    --hibernate
```
Output:

```
{
    "StoppingInstances": [
        {
            "CurrentState": {
                "Code": 64,
                "Name": "stopping"
            },
            "InstanceId": "i-1234567890abcdef0",
            "PreviousState": {
                "Code": 16,
                "Name": "running"
            }
        }
    ]
}
```
For more information, see [Hibernate your On-Demand Linux instance](https://docs.aws.amazon.com/AWSEC2/latest/UserGuide/Hibernate.html) in the *Amazon Elastic Cloud Compute User Guide*.
+  For API details, see [StopInstances](https://awscli.amazonaws.com/v2/documentation/api/latest/reference/ec2/stop-instances.html) in *AWS CLI Command Reference*.

## terminate-client-vpn-connections

<a name="ec2_TerminateClientVpnConnections_cli_topic"></a>

The following code example shows how to use terminate-client-vpn-connections.

AWS CLI
To terminate a connection to a Client VPN endpoint
The following terminate-client-vpn-connections example terminates the specified connection to the Client VPN endpoint.

```
aws ec2 terminate-client-vpn-connections \
    --client-vpn-endpoint-id {{vpn-endpoint-123456789abcabcde}} \
    --connection-id {{cvpn-connection-04edd76f5201e0cb8}}
```
Output:

```
{
    "ClientVpnEndpointId": "vpn-endpoint-123456789abcabcde",
    "ConnectionStatuses": [
        {
            "ConnectionId": "cvpn-connection-04edd76f5201e0cb8",
            "PreviousStatus": {
                "Code": "active"
            },
            "CurrentStatus": {
                "Code": "terminating"
            }
        }
    ]
}
```
For more information, see [Client Connections](https://docs.aws.amazon.com/vpn/latest/clientvpn-admin/cvpn-working-connections.html) in the *AWS Client VPN Administrator Guide*.
+  For API details, see [TerminateClientVpnConnections](https://awscli.amazonaws.com/v2/documentation/api/latest/reference/ec2/terminate-client-vpn-connections.html) in *AWS CLI Command Reference*.
