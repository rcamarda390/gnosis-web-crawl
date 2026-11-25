---
title: "Global Accelerator examples using AWS CLI: list-custom-routing-endpoint-groups"
category: cli
audience: agent
tags: ["aws-cli"]
source_url: https://docs.aws.amazon.com/cli/latest/userguide/cli_global-accelerator_code_examples.md
last_reviewed: 2026-11-25
verified_against: "AWS CLI v2 user guide snapshot 2026-11-25"
task: "Use Global Accelerator examples using AWS CLI: list-custom-routing-endpoint-groups."
relates_to:
  - by-subject/aws-cli/cli/aws-cli-cli-latest-userguide-cli-global-accelerator-code-examples.md
  - by-subject/aws-cli/cli/aws-cli-cli-latest-userguide-cli-global-accelerator-code-examples-10.md
  - by-subject/aws-cli/cli/aws-cli-cli-latest-userguide-cli-global-accelerator-code-examples-12.md
---

# Global Accelerator examples using AWS CLI

> Source: https://docs.aws.amazon.com/cli/latest/userguide/cli_global-accelerator_code_examples.md · Verified against: AWS CLI v2 user guide snapshot 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use Global Accelerator examples using AWS CLI: list-custom-routing-endpoint-groups.

## list-custom-routing-endpoint-groups

<a name="global-accelerator_ListCustomRoutingEndpointGroups_cli_topic"></a>

The following code example shows how to use list-custom-routing-endpoint-groups.

AWS CLI
To list endpoint groups for a listener in a custom routing accelerator
The following list-custom-routing-endpoint-groups example lists the endpoint groups for a listener in a custom routing accelerator.

```
aws globalaccelerator list-custom-routing-endpoint-groups \
    --listener-arn {{arn:aws:globalaccelerator::123456789012:accelerator/a1b2c3d4-5678-90ab-cdef-EXAMPLE11111/listener/abcdef1234}}
```
Output:

```
{
    "EndpointGroups": [
        {
            "EndpointGroupArn": "arn:aws:globalaccelerator::123456789012:accelerator/a1b2c3d4-5678-90ab-cdef-EXAMPLE11111/listener/abcdef1234/endpoint-group/ab88888example",
            "EndpointGroupRegion": "us-west-2",
            "DestinationDescriptions": [
                {
                    "FromPort": 80,
                    "ToPort": 80,
                    "Protocols": [
                        "TCP",
                        "UDP"
                    ]
                }
            ],
            "EndpointDescriptions": [
                {
                    "EndpointId": "subnet-abcd123example"
                }
            ]
        }
    ]
}
```
For more information, see [Endpoint groups for custom routing accelerators in AWS Global Accelerator](https://docs.aws.amazon.com/global-accelerator/latest/dg/about-custom-routing-endpoint-groups.html) in the *AWS Global Accelerator Developer Guide*.
+  For API details, see [ListCustomRoutingEndpointGroups](https://awscli.amazonaws.com/v2/documentation/api/latest/reference/globalaccelerator/list-custom-routing-endpoint-groups.html) in *AWS CLI Command Reference*.

## list-custom-routing-listeners

<a name="global-accelerator_ListCustomRoutingListeners_cli_topic"></a>

The following code example shows how to use list-custom-routing-listeners.

AWS CLI
To list listeners for custom routing accelerators
The following list-custom-routing-listeners example lists the listeners for a custom routing accelerator.

```
aws globalaccelerator list-custom-routing-listeners \
    --accelerator-arn {{arn:aws:globalaccelerator::123456789012:accelerator/a1b2c3d4-5678-90ab-cdef-EXAMPLE11111}}
```
Output:

```
{
    "Listeners": [
        {
            "ListenerArn": "arn:aws:globalaccelerator::123456789012:accelerator/a1b2c3d4-5678-90ab-cdef-EXAMPLE11111/listener/abcdef1234",
            "PortRanges": [
                {
                    "FromPort": 5000,
                    "ToPort": 10000
                }
            ]
        }
    ]
}
```
For more information, see [Listeners for custom routing accelerators in AWS Global Accelerator](https://docs.aws.amazon.com/global-accelerator/latest/dg/about-custom-routing-listeners.html) in the *AWS Global Accelerator Developer Guide*.
+  For API details, see [ListCustomRoutingListeners](https://awscli.amazonaws.com/v2/documentation/api/latest/reference/globalaccelerator/list-custom-routing-listeners.html) in *AWS CLI Command Reference*.

## list-custom-routing-port-mappings-by-destination

<a name="global-accelerator_ListCustomRoutingPortMappingsByDestination_cli_topic"></a>

The following code example shows how to use list-custom-routing-port-mappings-by-destination.

AWS CLI
To list the port mappings for a specific custom routing accelerator destination
The following list-custom-routing-port-mappings-by-destination example provides the port mappings for a specific destination EC2 server (at the destination address) for a custom routing accelerator.

```
aws globalaccelerator list-custom-routing-port-mappings-by-destination \
    --endpoint-id {{subnet-abcd123example}} \
    --destination-address {{198.51.100.52}}
```
Output:
