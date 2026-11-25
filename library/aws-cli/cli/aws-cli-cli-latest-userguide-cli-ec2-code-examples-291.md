---
title: "Amazon EC2 examples using AWS CLI: register-instance-event-notification-attributes"
category: cli
audience: agent
tags: ["aws-cli"]
source_url: https://docs.aws.amazon.com/cli/latest/userguide/cli_ec2_code_examples.md
last_reviewed: 2026-11-25
verified_against: "AWS CLI v2 user guide snapshot 2026-11-25"
task: "Use Amazon EC2 examples using AWS CLI: register-instance-event-notification-attributes."
relates_to:
  - by-subject/aws-cli/cli/aws-cli-cli-latest-userguide-cli-ec2-code-examples.md
  - by-subject/aws-cli/cli/aws-cli-cli-latest-userguide-cli-ec2-code-examples-290.md
  - by-subject/aws-cli/cli/aws-cli-cli-latest-userguide-cli-ec2-code-examples-292.md
---

# Amazon EC2 examples using AWS CLI

> Source: https://docs.aws.amazon.com/cli/latest/userguide/cli_ec2_code_examples.md · Verified against: AWS CLI v2 user guide snapshot 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use Amazon EC2 examples using AWS CLI: register-instance-event-notification-attributes.

## register-instance-event-notification-attributes

<a name="ec2_RegisterInstanceEventNotificationAttributes_cli_topic"></a>

The following code example shows how to use register-instance-event-notification-attributes.

AWS CLI
Example 1: To include all tags in event notifications
The following register-instance-event-notification-attributes example includes all tags in event notifications.

```
aws ec2 register-instance-event-notification-attributes \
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
For more information, see [Scheduled events for your instances](https://docs.aws.amazon.com/AWSEC2/latest/UserGuide/monitoring-instances-status-check_sched.html) in the *Amazon EC2 User Guide*.
Example 2: To include specific tags in event notifications
The following register-instance-event-notification-attributes example includes the specified tags in event notifications. You cannot specify tags if IncludeAllTagsOfInstance is true.

```
aws ec2 register-instance-event-notification-attributes \
    --instance-tag-attribute InstanceTagKeys="tag-key1","tag-key2"
```
Output:

```
{
    "InstanceTagAttribute": {
        "InstanceTagKeys": [
            "tag-key1",
            "tag-key2"
        ],
        "IncludeAllTagsOfInstance": false
    }
}
```
For more information, see [Scheduled events for your instances](https://docs.aws.amazon.com/AWSEC2/latest/UserGuide/monitoring-instances-status-check_sched.html) in the *Amazon EC2 User Guide*.
+  For API details, see [RegisterInstanceEventNotificationAttributes](https://awscli.amazonaws.com/v2/documentation/api/latest/reference/ec2/register-instance-event-notification-attributes.html) in *AWS CLI Command Reference*.

## register-transit-gateway-multicast-group-members

<a name="ec2_RegisterTransitGatewayMulticastGroupMembers_cli_topic"></a>

The following code example shows how to use register-transit-gateway-multicast-group-members.

AWS CLI
To view the information about the transit gateway multicast domain associations
The following register-transit-gateway-multicast-group-members example returns the associations for the specified multicast domain.

```
aws ec2 register-transit-gateway-multicast-group-members \
    --transit-gateway-multicast-domain-id {{tgw-mcast-domain-0c4905cef79d6e597}} \
    --group-ip-address {{224.0.1.0}} \
    --network-interface-ids {{eni-0e246d32695012e81}}
```
Output:

```
{
    "RegisteredMulticastGroupMembers": {
        "TransitGatewayMulticastDomainId": "tgw-mcast-domain-0c4905cef79d6e597",
        "RegisteredNetworkInterfaceIds": [
            "eni-0e246d32695012e81"
        ],
        "GroupIpAddress": "224.0.1.0"
    }
}
```
For more information, see [Multicast domains](https://docs.aws.amazon.com/vpc/latest/tgw/multicast-domains-about.html) in the *Transit Gateways User Guide*.
+  For API details, see [RegisterTransitGatewayMulticastGroupMembers](https://awscli.amazonaws.com/v2/documentation/api/latest/reference/ec2/register-transit-gateway-multicast-group-members.html) in *AWS CLI Command Reference*.
