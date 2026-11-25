---
title: "Amazon EC2 examples using AWS CLI: get-transit-gateway-route-table-propagations"
category: cli
audience: agent
tags: ["aws-cli"]
source_url: https://docs.aws.amazon.com/cli/latest/userguide/cli_ec2_code_examples.md
last_reviewed: 2026-11-25
verified_against: "AWS CLI v2 user guide snapshot 2026-11-25"
task: "Use Amazon EC2 examples using AWS CLI: get-transit-gateway-route-table-propagations."
relates_to:
  - by-subject/aws-cli/cli/aws-cli-cli-latest-userguide-cli-ec2-code-examples.md
  - by-subject/aws-cli/cli/aws-cli-cli-latest-userguide-cli-ec2-code-examples-251.md
  - by-subject/aws-cli/cli/aws-cli-cli-latest-userguide-cli-ec2-code-examples-253.md
---

# Amazon EC2 examples using AWS CLI

> Source: https://docs.aws.amazon.com/cli/latest/userguide/cli_ec2_code_examples.md · Verified against: AWS CLI v2 user guide snapshot 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use Amazon EC2 examples using AWS CLI: get-transit-gateway-route-table-propagations.

## get-transit-gateway-route-table-propagations

<a name="ec2_GetTransitGatewayRouteTablePropagations_cli_topic"></a>

The following code example shows how to use get-transit-gateway-route-table-propagations.

AWS CLI
To display information about the route table propagations for the specified transit gateway route table
The following get-transit-gateway-route-table-propagations example returns the route table propagations for the specified route table.

```
aws ec2 get-transit-gateway-route-table-propagations \
    --transit-gateway-route-table-id {{tgw-rtb-002573ed1eEXAMPLE}}
```
Output:

```
{
    "TransitGatewayRouteTablePropagations": [
        {
            "TransitGatewayAttachmentId": "tgw-attach-01f8100bc7EXAMPLE",
            "ResourceId": "vpc-3EXAMPLE",
            "ResourceType": "vpc",
            "State": "enabled"
        },
        {
            "TransitGatewayAttachmentId": "tgw-attach-08e0bc912cEXAMPLE",
            "ResourceId": "a1b2c3d4-5678-90ab-cdef-EXAMPLE11111",
            "ResourceType": "direct-connect-gateway",
            "State": "enabled"
        },
        {
            "TransitGatewayAttachmentId": "tgw-attach-0a89069f57EXAMPLE",
            "ResourceId": "a1b2c3d4-5678-90ab-cdef-EXAMPLE22222",
            "ResourceType": "direct-connect-gateway",
            "State": "enabled"
        }
    ]
}
```
For more information, see [Transit gateway route tables](https://docs.aws.amazon.com/vpc/latest/tgw/tgw-route-tables.html) in the *Transit Gateways Guide*.
+  For API details, see [GetTransitGatewayRouteTablePropagations](https://awscli.amazonaws.com/v2/documentation/api/latest/reference/ec2/get-transit-gateway-route-table-propagations.html) in *AWS CLI Command Reference*.

## get-verified-access-endpoint-policy

<a name="ec2_GetVerifiedAccessEndpointPolicy_cli_topic"></a>

The following code example shows how to use get-verified-access-endpoint-policy.

AWS CLI
To get the Verified Access policy of an endpoint
The following get-verified-access-endpoint-policy example gets the Verified Access policy of the specified endpoint.

```
aws ec2 get-verified-access-endpoint-policy \
    --verified-access-endpoint-id {{vae-066fac616d4d546f2}}
```
Output:

```
{
    "PolicyEnabled": true,
    "PolicyDocument": "permit(principal,action,resource)\nwhen {\n    context.identity.groups.contains(\"finance\") &&\n    context.identity.email_verified == true\n};"
}
```
For more information, see [Verified Access policies](https://docs.aws.amazon.com/verified-access/latest/ug/auth-policies.html) in the *AWS Verified Access User Guide*.
+  For API details, see [GetVerifiedAccessEndpointPolicy](https://awscli.amazonaws.com/v2/documentation/api/latest/reference/ec2/get-verified-access-endpoint-policy.html) in *AWS CLI Command Reference*.

## get-verified-access-group-policy

<a name="ec2_GetVerifiedAccessGroupPolicy_cli_topic"></a>

The following code example shows how to use get-verified-access-group-policy.

AWS CLI
To get the Verified Access policy of a group
The following get-verified-access-group-policy example gets the Verified Access policy of the specified group.

```
aws ec2 get-verified-access-group-policy \
    --verified-access-group-id {{vagr-0dbe967baf14b7235}}
```
Output:

```
{
    "PolicyEnabled": true,
    "PolicyDocument": "permit(principal,action,resource)\nwhen {\n    context.identity.groups.contains(\"finance\") &&\n    context.identity.email_verified == true\n};"
}
```
For more information, see [Verified Access groups](https://docs.aws.amazon.com/verified-access/latest/ug/verified-access-groups.html) in the *AWS Verified Access User Guide*.
+  For API details, see [GetVerifiedAccessGroupPolicy](https://awscli.amazonaws.com/v2/documentation/api/latest/reference/ec2/get-verified-access-group-policy.html) in *AWS CLI Command Reference*.
