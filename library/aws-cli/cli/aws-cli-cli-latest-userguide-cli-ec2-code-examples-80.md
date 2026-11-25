---
title: "Amazon EC2 examples using AWS CLI: delete-instance-event-window"
category: cli
audience: agent
tags: ["aws-cli"]
source_url: https://docs.aws.amazon.com/cli/latest/userguide/cli_ec2_code_examples.md
last_reviewed: 2026-11-25
verified_against: "AWS CLI v2 user guide snapshot 2026-11-25"
task: "Use Amazon EC2 examples using AWS CLI: delete-instance-event-window."
relates_to:
  - by-subject/aws-cli/cli/aws-cli-cli-latest-userguide-cli-ec2-code-examples.md
  - by-subject/aws-cli/cli/aws-cli-cli-latest-userguide-cli-ec2-code-examples-79.md
  - by-subject/aws-cli/cli/aws-cli-cli-latest-userguide-cli-ec2-code-examples-81.md
---

# Amazon EC2 examples using AWS CLI

> Source: https://docs.aws.amazon.com/cli/latest/userguide/cli_ec2_code_examples.md · Verified against: AWS CLI v2 user guide snapshot 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use Amazon EC2 examples using AWS CLI: delete-instance-event-window.

## delete-instance-event-window

<a name="ec2_DeleteInstanceEventWindow_cli_topic"></a>

The following code example shows how to use delete-instance-event-window.

AWS CLI
Example 1: To delete an event window
The following delete-instance-event-window example deletes an event window.

```
aws ec2 delete-instance-event-window \
    --instance-event-window-id {{iew-0abcdef1234567890}}
```
Output:

```
{
    "InstanceEventWindowState": {
        "InstanceEventWindowId": "iew-0abcdef1234567890",
        "State": "deleting"
    }
}
```
For information about event window constraints, see [Considerations](https://docs.aws.amazon.com/AWSEC2/latest/UserGuide/event-windows.html#event-windows-considerations) in the *Amazon EC2 User Guide*.
Example 2: To force delete an event window
The following delete-instance-event-window example force deletes an event window if the event window is currently associated with targets.

```
aws ec2 delete-instance-event-window \
    --instance-event-window-id {{iew-0abcdef1234567890}} \
    --force-delete
```
Output:

```
{
    "InstanceEventWindowState": {
        "InstanceEventWindowId": "iew-0abcdef1234567890",
        "State": "deleting"
    }
}
```
For information about event window constraints, see [Considerations](https://docs.aws.amazon.com/AWSEC2/latest/UserGuide/event-windows.html#event-windows-considerations) in the *Amazon EC2 User Guide*.
+  For API details, see [DeleteInstanceEventWindow](https://awscli.amazonaws.com/v2/documentation/api/latest/reference/ec2/delete-instance-event-window.html) in *AWS CLI Command Reference*.

## delete-internet-gateway

<a name="ec2_DeleteInternetGateway_cli_topic"></a>

The following code example shows how to use delete-internet-gateway.

AWS CLI
To delete an internet gateway
The following delete-internet-gateway example deletes the specified internet gateway.

```
aws ec2 delete-internet-gateway \
    --internet-gateway-id {{igw-0d0fb496b3EXAMPLE}}
```
This command produces no output.
For more information, see [Internet gateways](https://docs.aws.amazon.com/vpc/latest/userguide/VPC_Internet_Gateway.html) in the *Amazon VPC User Guide*.
+  For API details, see [DeleteInternetGateway](https://awscli.amazonaws.com/v2/documentation/api/latest/reference/ec2/delete-internet-gateway.html) in *AWS CLI Command Reference*.
