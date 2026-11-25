---
title: "Global Accelerator examples using AWS CLI: update-custom-routing-accelerator"
category: cli
audience: agent
tags: ["aws-cli"]
source_url: https://docs.aws.amazon.com/cli/latest/userguide/cli_global-accelerator_code_examples.md
last_reviewed: 2026-11-25
verified_against: "AWS CLI v2 user guide snapshot 2026-11-25"
task: "Use Global Accelerator examples using AWS CLI: update-custom-routing-accelerator."
relates_to:
  - by-subject/aws-cli/cli/aws-cli-cli-latest-userguide-cli-global-accelerator-code-examples.md
  - by-subject/aws-cli/cli/aws-cli-cli-latest-userguide-cli-global-accelerator-code-examples-15.md
  - by-subject/aws-cli/cli/aws-cli-cli-latest-userguide-cli-global-accelerator-code-examples-17.md
---

# Global Accelerator examples using AWS CLI

> Source: https://docs.aws.amazon.com/cli/latest/userguide/cli_global-accelerator_code_examples.md · Verified against: AWS CLI v2 user guide snapshot 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use Global Accelerator examples using AWS CLI: update-custom-routing-accelerator.

## update-custom-routing-accelerator

<a name="global-accelerator_UpdateCustomRoutingAccelerator_cli_topic"></a>

The following code example shows how to use update-custom-routing-accelerator.

AWS CLI
To update a custom routing accelerator
The following update-custom-routing-accelerator example modifies a custom routing accelerator to change the accelerator name.

```
aws globalaccelerator update-custom-routing-accelerator \
    --accelerator-arn {{arn:aws:globalaccelerator::123456789012:accelerator/a1b2c3d4-5678-90ab-cdef-EXAMPLE11111}} \
    --name {{ExampleCustomRoutingAcceleratorNew}}
```
Output:

```
{
    "Accelerator": {
        "AcceleratorArn": "arn:aws:globalaccelerator::123456789012:accelerator/a1b2c3d4-5678-90ab-cdef-EXAMPLE11111",
        "IpAddressType": "IPV4",
        "Name": "ExampleCustomRoutingAcceleratorNew",
        "Enabled": true,
        "Status": "IN_PROGRESS",
        "IpSets": [
            {
                "IpAddresses": [
                    "192.0.2.250",
                    "198.51.100.52"
                ],
                "IpFamily": "IPv4"
            }
        ],
        "DnsName":"a1234567890abcdef.awsglobalaccelerator.com",
        "CreatedTime": 1232394847,
        "LastModifiedTime": 1232395654
    }
}
```
For more information, see [Custom routing accelerators in AWS Global Accelerator](https://docs.aws.amazon.com/global-accelerator/latest/dg/about-custom-routing-accelerators.html) in the *AWS Global Accelerator Developer Guide*.
+  For API details, see [UpdateCustomRoutingAccelerator](https://awscli.amazonaws.com/v2/documentation/api/latest/reference/globalaccelerator/update-custom-routing-accelerator.html) in *AWS CLI Command Reference*.

## update-custom-routing-listener

<a name="global-accelerator_UpdateCustomRoutingListener_cli_topic"></a>

The following code example shows how to use update-custom-routing-listener.

AWS CLI
To update a listener for a custom routing accelerator
The following update-custom-routing-listener example updates a listener to change the port range.

```
aws globalaccelerator update-custom-routing-listener \
    --listener-arn {{arn:aws:globalaccelerator::123456789012:accelerator/a1b2c3d4-5678-90ab-cdef-EXAMPLE11111/listener/0123vxyz}} \
    --port-ranges {{FromPort=10000,ToPort=20000}}
```
Output:

```
{
    "Listener": {
        "ListenerArn": "arn:aws:globalaccelerator::123456789012:accelerator/a1b2c3d4-5678-90ab-cdef-EXAMPLE11111/listener/0123vxyz",
        "PortRanges": [
            {
                "FromPort": 10000,
                "ToPort": 20000
            }
        ]
    }
}
```
For more information, see [Listeners for custom routing accelerators in AWS Global Accelerator](https://docs.aws.amazon.com/global-accelerator/latest/dg/about-custom-routing-listeners.html) in the *AWS Global Accelerator Developer Guide*.
+  For API details, see [UpdateCustomRoutingListener](https://awscli.amazonaws.com/v2/documentation/api/latest/reference/globalaccelerator/update-custom-routing-listener.html) in *AWS CLI Command Reference*.

## update-endpoint-group

<a name="global-accelerator_UpdateEndpointGroup_cli_topic"></a>

The following code example shows how to use update-endpoint-group.

AWS CLI
To update an endpoint group
The following update-endpoint-group example adds three endpoints to an endpoint group: an Elastic IP address, an ALB, and an NLB.

```
aws globalaccelerator update-endpoint-group \
    --endpoint-group-arn {{arn:aws:globalaccelerator::123456789012:accelerator/a1b2c3d4-5678-90ab-cdef-EXAMPLE11111/listener/a1b2c3d4-5678-90ab-cdef-EXAMPLE22222/endpoint-group/ab88888example}} \
    --endpoint-configurations {{EndpointId=eipalloc-eip01234567890abc,Weight=128}} {{EndpointId=arn:aws:elasticloadbalancing:us-west-2:123456789012:loadbalancer/app/ALBTesting/alb01234567890xyz,Weight=128}} {{EndpointId=arn:aws:elasticloadbalancing:us-west-2:123456789012:loadbalancer/net/NLBTesting/alb01234567890qrs,Weight=128}}
```
Output:
