---
title: "Amazon EC2 examples using AWS CLI: modify-vpc-endpoint"
category: cli
audience: agent
tags: ["aws-cli"]
source_url: https://docs.aws.amazon.com/cli/latest/userguide/cli_ec2_code_examples.md
last_reviewed: 2026-11-25
verified_against: "AWS CLI v2 user guide snapshot 2026-11-25"
task: "Use Amazon EC2 examples using AWS CLI: modify-vpc-endpoint."
relates_to:
  - by-subject/aws-cli/cli/aws-cli-cli-latest-userguide-cli-ec2-code-examples.md
  - by-subject/aws-cli/cli/aws-cli-cli-latest-userguide-cli-ec2-code-examples-283.md
  - by-subject/aws-cli/cli/aws-cli-cli-latest-userguide-cli-ec2-code-examples-285.md
---

# Amazon EC2 examples using AWS CLI

> Source: https://docs.aws.amazon.com/cli/latest/userguide/cli_ec2_code_examples.md · Verified against: AWS CLI v2 user guide snapshot 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use Amazon EC2 examples using AWS CLI: modify-vpc-endpoint.

## modify-vpc-endpoint

<a name="ec2_ModifyVpcEndpoint_cli_topic"></a>

The following code example shows how to use modify-vpc-endpoint.

AWS CLI
Example 1: To modify a gateway endpoint
The following modify-vpc-endpoint example modifies gateway endpoint vpce-1a2b3c4d by associating route table rtb-aaa222bb with the endpoint, and resetting the policy document.

```
aws ec2 modify-vpc-endpoint \
    --vpc-endpoint-id {{vpce-1a2b3c4d}} \
    --add-route-table-ids {{rtb-aaa222bb}} \
    --reset-policy
```
Output:

```
{
    "Return": true
}
```
For more information, see [Gateway endpoints](https://docs.aws.amazon.com/vpc/latest/privatelink/gateway-endpoints.html) in the *AWS PrivateLink User Guide*.
Example 2: To modify an interface endpoint
The following modify-vpc-endpoint example modifies interface endpoint vpce-0fe5b17a0707d6fa5 by adding subnet subnet-d6fcaa8d to the endpoint.

```
aws ec2 modify-vpc-endpoint \
    --vpc-endpoint-id {{vpce-0fe5b17a0707d6fa5}} \
    --add-subnet-ids {{subnet-d6fcaa8d}}
```
Output:

```
{
    "Return": true
}
```
For more information, see [Access an AWS service using an interface VPC endpoint](https://docs.aws.amazon.com/vpc/latest/privatelink/create-interface-endpoint.html) in the *AWS PrivateLink User Guide*.
+  For API details, see [ModifyVpcEndpoint](https://awscli.amazonaws.com/v2/documentation/api/latest/reference/ec2/modify-vpc-endpoint.html) in *AWS CLI Command Reference*.

## modify-vpc-peering-connection-options

<a name="ec2_ModifyVpcPeeringConnectionOptions_cli_topic"></a>

The following code example shows how to use modify-vpc-peering-connection-options.

AWS CLI
Example 1: To enable communication over a VPC peering connection from your local ClassicLink connection
The following modify-vpc-peering-connection-options example modifies the VPC peering connection options for peering connection pcx-aaaabbbb to enable a local ClassicLink connection to communicate with the peer VPC. In this example, the owner of the requester VPC modifies the options.

```
aws ec2 modify-vpc-peering-connection-options \
    --vpc-peering-connection-id {{pcx-aaaabbbb}} \
    --requester-peering-connection-options {{AllowEgressFromLocalClassicLinkToRemoteVpc=true}}
```
Output:

```
{
    "RequesterPeeringConnectionOptions": {
        "AllowEgressFromLocalClassicLinkToRemoteVpc": true
    }
}
```
Example 2: To enable communication over a VPC peering connection from your local VPC to a remote ClassicLink connection
The following modify-vpc-peering-connection-options example modifies the VPC peering connection options for pcx-aaaabbbb to enable the local VPC to communicate with the ClassicLink connection in the peer VPC. In this example, the owner of the accepter VPC modifies the options.

```
aws ec2 modify-vpc-peering-connection-options \
    --vpc-peering-connection-id {{pcx-aaaabbbb}} \
    --accepter-peering-connection-options {{AllowEgressFromLocalVpcToRemoteClassicLink=true}}
```
Output:

```
{
    "AccepterPeeringConnectionOptions": {
        "AllowEgressFromLocalVpcToRemoteClassicLink": true
    }
}
```
Example 3: To enable DNS resolution support for the VPC peering connection
The following modify-vpc-peering-connection-options example modifies the VPC peering connection options for pcx-aaaabbbb to enable the local VPC to resolve public DNS hostnames to private IP addresses when queried from instances in the peer VPC. In this example, the owner of the requester VPC modifies the options.
