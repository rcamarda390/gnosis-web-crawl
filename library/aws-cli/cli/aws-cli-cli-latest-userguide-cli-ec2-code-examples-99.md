---
title: "Amazon EC2 examples using AWS CLI: deregister-instance-event-notification-attributes"
category: cli
audience: agent
tags: ["aws-cli"]
source_url: https://docs.aws.amazon.com/cli/latest/userguide/cli_ec2_code_examples.md
last_reviewed: 2026-11-25
verified_against: "AWS CLI v2 user guide snapshot 2026-11-25"
task: "Use Amazon EC2 examples using AWS CLI: deregister-instance-event-notification-attributes."
relates_to:
  - by-subject/aws-cli/cli/aws-cli-cli-latest-userguide-cli-ec2-code-examples.md
  - by-subject/aws-cli/cli/aws-cli-cli-latest-userguide-cli-ec2-code-examples-98.md
  - by-subject/aws-cli/cli/aws-cli-cli-latest-userguide-cli-ec2-code-examples-100.md
---

# Amazon EC2 examples using AWS CLI

> Source: https://docs.aws.amazon.com/cli/latest/userguide/cli_ec2_code_examples.md · Verified against: AWS CLI v2 user guide snapshot 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use Amazon EC2 examples using AWS CLI: deregister-instance-event-notification-attributes.

## deregister-instance-event-notification-attributes

<a name="ec2_DeregisterInstanceEventNotificationAttributes_cli_topic"></a>

The following code example shows how to use deregister-instance-event-notification-attributes.

AWS CLI
Example 1: To remove all tags from event notifications
The following deregister-instance-event-notification-attributes example removes IncludeAllTagsOfInstance=true, which has the effect of setting IncludeAllTagsOfInstance to false.

```
aws ec2 deregister-instance-event-notification-attributes \
    --instance-tag-attribute {{IncludeAllTagsOfInstance=true}}
```
Output:

```
{
    "InstanceTagAttribute": {
        "InstanceTagKeys": [],
        "IncludeAllTagsOfInstance": true
    }
}
```
For more information, see [Scheduled events for Amazon EC2 instances](https://docs.aws.amazon.com/AWSEC2/latest/UserGuide/monitoring-instances-status-check_sched.html) in the *Amazon EC2 User Guide*.
Example 2: To remove specific tags from event notifications
The following deregister-instance-event-notification-attributes example removes the specified tag from the tags included in event notifications. To describe the remaining tags included in event notifications, use describe-instance-event-notification-attributes.

```
aws ec2 deregister-instance-event-notification-attributes \
    --instance-tag-attribute InstanceTagKeys="tag-key2"
```
Output:

```
{
    "InstanceTagAttribute": {
        "InstanceTagKeys": [
            "tag-key2"
        ],
        "IncludeAllTagsOfInstance": false
    }
}
```
For more information, see [Scheduled events for Amazon EC2 instances](https://docs.aws.amazon.com/AWSEC2/latest/UserGuide/monitoring-instances-status-check_sched.html) in the *Amazon EC2 User Guide*.
+  For API details, see [DeregisterInstanceEventNotificationAttributes](https://awscli.amazonaws.com/v2/documentation/api/latest/reference/ec2/deregister-instance-event-notification-attributes.html) in *AWS CLI Command Reference*.

## deregister-transit-gateway-multicast-group-members

<a name="ec2_DeregisterTransitGatewayMulticastGroupMembers_cli_topic"></a>

The following code example shows how to use deregister-transit-gateway-multicast-group-members.

AWS CLI
To deregister group members from a multicast group
The following deregister-transit-gateway-multicast-group-members example deregisters the specified network interface group member from the transit gateway multicast group.

```
aws ec2 deregister-transit-gateway-multicast-group-members \
    --transit-gateway-multicast-domain-id {{tgw-mcast-domain-0c4905cef7EXAMPLE}} \
    --group-ip-address {{224.0.1.0}} \
    --network-interface-ids {{eni-0e246d3269EXAMPLE}}
```
Output:

```
{
    "DeregisteredMulticastGroupMembers": {
        "TransitGatewayMulticastDomainId": "tgw-mcast-domain-0c4905cef7EXAMPLE",
        "DeregisteredNetworkInterfaceIds": [
            "eni-0e246d3269EXAMPLE"
        ],
        "GroupIpAddress": "224.0.1.0"
    }
}
```
For more information, see [Deregister members from a multicast group in AWS Transit Gateway](https://docs.aws.amazon.com/vpc/latest/tgw/remove-members-multicast-group.html) in the *AWS Transit Gateways Users Guide*.
+  For API details, see [DeregisterTransitGatewayMulticastGroupMembers](https://awscli.amazonaws.com/v2/documentation/api/latest/reference/ec2/deregister-transit-gateway-multicast-group-members.html) in *AWS CLI Command Reference*.
