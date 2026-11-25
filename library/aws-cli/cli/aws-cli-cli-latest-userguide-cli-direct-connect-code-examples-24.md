---
title: "Direct Connect examples using AWS CLI: tag-resource"
category: cli
audience: agent
tags: ["aws-cli"]
source_url: https://docs.aws.amazon.com/cli/latest/userguide/cli_direct-connect_code_examples.md
last_reviewed: 2026-11-25
verified_against: "AWS CLI v2 user guide snapshot 2026-11-25"
task: "Use Direct Connect examples using AWS CLI: tag-resource."
relates_to:
  - by-subject/aws-cli/cli/aws-cli-cli-latest-userguide-cli-direct-connect-code-examples.md
  - by-subject/aws-cli/cli/aws-cli-cli-latest-userguide-cli-direct-connect-code-examples-23.md
  - by-subject/aws-cli/cli/aws-cli-cli-latest-userguide-cli-direct-connect-code-examples-25.md
---

# Direct Connect examples using AWS CLI

> Source: https://docs.aws.amazon.com/cli/latest/userguide/cli_direct-connect_code_examples.md · Verified against: AWS CLI v2 user guide snapshot 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use Direct Connect examples using AWS CLI: tag-resource.

## tag-resource

<a name="direct-connect_TagResource_cli_topic"></a>

The following code example shows how to use tag-resource.

AWS CLI
To add a tag to an AWS Direct Connect resource
The following tag-resource example adds a tag with a key of Name and a value of VAConnection to the connection dxcon-abcabc12.

```
aws directconnect tag-resource \
    --resource-arn {{arn:aws:directconnect:us-west-2:123456789012:dxcon/dxcon-abcabc12}} \
    --tags {{"key=Name,value=VAConnection"}}
```
This command produces no output.
For more information, see [Tag AWS Direct Connect resources](https://docs.aws.amazon.com/directconnect/latest/UserGuide/using-tags.html) in the *AWS Direct Connect User Guide*.
+  For API details, see [TagResource](https://awscli.amazonaws.com/v2/documentation/api/latest/reference/directconnect/tag-resource.html) in *AWS CLI Command Reference*.

## untag-resource

<a name="direct-connect_UntagResource_cli_topic"></a>

The following code example shows how to use untag-resource.

AWS CLI
To remove a tag from an AWS Direct Connect resource
The following untag-resource example removes the tag with the key Name from connection dxcon-abcabc12.

```
aws directconnect untag-resource \
    --resource-arn {{arn:aws:directconnect:us-west-2:123456789012:dxcon/dxcon-abcabc12}} \
    --tag-keys {{Name}}
```
This command produces no output.
For more information, see [Tag AWS Direct Connect resources](https://docs.aws.amazon.com/directconnect/latest/UserGuide/using-tags.html) in the *AWS Direct Connect User Guide*.
+  For API details, see [UntagResource](https://awscli.amazonaws.com/v2/documentation/api/latest/reference/directconnect/untag-resource.html) in *AWS CLI Command Reference*.

## update-direct-connect-gateway-association

<a name="direct-connect_UpdateDirectConnectGatewayAssociation_cli_topic"></a>

The following code example shows how to use update-direct-connect-gateway-association.

AWS CLI
To update the specified attributes of the Direct Connect gateway association
The following update-direct-connect-gateway-association example adds the specified CIDR block to a Direct Connect gateway association.

```
aws directconnect update-direct-connect-gateway-association \
    --association-id {{a1b2c3d4-5678-90ab-cdef-EXAMPLE11111}} \
    --add-allowed-prefixes-to-direct-connect-gateway {{cidr=192.168.2.0/30}}
```
Output:

```
{
    "directConnectGatewayAssociation": {
        "directConnectGatewayId": "a1b2c3d4-5678-90ab-cdef-EXAMPLE22222",
        "directConnectGatewayOwnerAccount": "123456789012",
        "associationState": "updating",
        "associatedGateway": {
            "id": "tgw-02f776b1a7EXAMPLE",
            "type": "transitGateway",
            "ownerAccount": "123456789012",
            "region": "us-west-2"
        },
        "associationId": "a1b2c3d4-5678-90ab-cdef-EXAMPLE11111",
        "allowedPrefixesToDirectConnectGateway": [
            {
                "cidr": "192.168.2.0/30"
            },
            {
                "cidr": "192.168.1.0/30"
            }
        ]
    }
}
```
For more information, see [Working with Direct Connect Gateways](https://docs.aws.amazon.com/directconnect/latest/UserGuide/direct-connect-gateways.html) in the *AWS Direct Connect User Guide*.
+  For API details, see [UpdateDirectConnectGatewayAssociation](https://awscli.amazonaws.com/v2/documentation/api/latest/reference/directconnect/update-direct-connect-gateway-association.html) in *AWS CLI Command Reference*.
