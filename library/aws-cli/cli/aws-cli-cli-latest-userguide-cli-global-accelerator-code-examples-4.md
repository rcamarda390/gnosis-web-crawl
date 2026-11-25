---
title: "Global Accelerator examples using AWS CLI: create-custom-routing-listener"
category: cli
audience: agent
tags: ["aws-cli"]
source_url: https://docs.aws.amazon.com/cli/latest/userguide/cli_global-accelerator_code_examples.md
last_reviewed: 2026-11-25
verified_against: "AWS CLI v2 user guide snapshot 2026-11-25"
task: "Use Global Accelerator examples using AWS CLI: create-custom-routing-listener."
relates_to:
  - by-subject/aws-cli/cli/aws-cli-cli-latest-userguide-cli-global-accelerator-code-examples.md
  - by-subject/aws-cli/cli/aws-cli-cli-latest-userguide-cli-global-accelerator-code-examples-3.md
  - by-subject/aws-cli/cli/aws-cli-cli-latest-userguide-cli-global-accelerator-code-examples-5.md
---

# Global Accelerator examples using AWS CLI

> Source: https://docs.aws.amazon.com/cli/latest/userguide/cli_global-accelerator_code_examples.md · Verified against: AWS CLI v2 user guide snapshot 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use Global Accelerator examples using AWS CLI: create-custom-routing-listener.

## create-custom-routing-listener

<a name="global-accelerator_CreateCustomRoutingListener_cli_topic"></a>

The following code example shows how to use create-custom-routing-listener.

AWS CLI
To create a listener for a custom routing accelerator
The following create-custom-routing-listener example creates a listener with a port range from 5000 to 10000 for a custom routing accelerator.

```
aws globalaccelerator create-custom-routing-listener \
    --accelerator-arn {{arn:aws:globalaccelerator::123456789012:accelerator/a1b2c3d4-5678-90ab-cdef-EXAMPLE11111}} \
    --port-ranges {{FromPort=5000,ToPort=10000}}
```
Output:

```
{
    "Listener": {
        "PortRanges": [
            {
                "FromPort": 5000,
                "ToPort": 10000
            }
        ],
        "ListenerArn": "arn:aws:globalaccelerator::123456789012:accelerator/a1b2c3d4-5678-90ab-cdef-EXAMPLE11111/listener/0123vxyz"
    }
}
```
For more information, see [Listeners for custom routing accelerators in AWS Global Accelerator](https://docs.aws.amazon.com/global-accelerator/latest/dg/about-custom-routing-listeners.html) in the *AWS Global Accelerator Developer Guide*.
+  For API details, see [CreateCustomRoutingListener](https://awscli.amazonaws.com/v2/documentation/api/latest/reference/globalaccelerator/create-custom-routing-listener.html) in *AWS CLI Command Reference*.

## create-endpoint-group

<a name="global-accelerator_CreateEndpointGroup_cli_topic"></a>

The following code example shows how to use create-endpoint-group.

AWS CLI
To create an endpoint group
The following create-endpoint-group example creates an endpoint group with one endpoint.

```
aws globalaccelerator create-endpoint-group \
    --listener-arn {{arn:aws:globalaccelerator::123456789012:accelerator/a1b2c3d4-5678-90ab-cdef-EXAMPLE11111/listener/0123vxyz}} \
    --endpoint-group-region {{us-west-2}} \
    --endpoint-configurations {{EndpointId=i-1234567890abcdef0,Weight=128}}
```
Output:

```
{
    "EndpointGroup": {
        "TrafficDialPercentage": 100.0,
        "EndpointDescriptions": [
            {
                "Weight": 128,
                "EndpointId": "i-1234567890abcdef0"
            }
        ],
        "EndpointGroupArn": "arn:aws:globalaccelerator::123456789012:accelerator/a1b2c3d4-5678-90ab-cdef-EXAMPLE11111/listener/0123vxyz/endpoint-group/098765zyxwvu",
        "EndpointGroupRegion": "us-west-2"
    }
}
```
For more information, see [Endpoint groups in AWS Global Accelerator](https://docs.aws.amazon.com/global-accelerator/latest/dg/about-endpoint-groups.html) in the *AWS Global Accelerator Developer Guide*.
+  For API details, see [CreateEndpointGroup](https://awscli.amazonaws.com/v2/documentation/api/latest/reference/globalaccelerator/create-endpoint-group.html) in *AWS CLI Command Reference*.

## create-listener

<a name="global-accelerator_CreateListener_cli_topic"></a>

The following code example shows how to use create-listener.

AWS CLI
To create a listener
The following create-listener example creates a listener with two ports.

```
aws globalaccelerator create-listener \
    --accelerator-arn {{arn:aws:globalaccelerator::123456789012:accelerator/a1b2c3d4-5678-90ab-cdef-EXAMPLE11111}} \
    --port-ranges {{FromPort=80,ToPort=80}} {{FromPort=81,ToPort=81}} \
    --protocol {{TCP}}
```
Output:

```
{
    "Listener": {
        "PortRanges": [
            {
                "ToPort": 80,
                "FromPort": 80
            },
            {
                "ToPort": 81,
                "FromPort": 81
            }
        ],
        "ClientAffinity": "NONE",
        "Protocol": "TCP",
        "ListenerArn": "arn:aws:globalaccelerator::123456789012:accelerator/a1b2c3d4-5678-90ab-cdef-EXAMPLE11111/listener/0123vxyz"
    }
}
```
For more information, see [Listeners in AWS Global Accelerator](https://docs.aws.amazon.com/global-accelerator/latest/dg/about-listeners.html) in the *AWS Global Accelerator Developer Guide*.
+  For API details, see [CreateListener](https://awscli.amazonaws.com/v2/documentation/api/latest/reference/globalaccelerator/create-listener.html) in *AWS CLI Command Reference*.
