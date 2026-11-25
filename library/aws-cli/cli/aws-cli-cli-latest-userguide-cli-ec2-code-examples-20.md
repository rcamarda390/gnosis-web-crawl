---
title: "Amazon EC2 examples using AWS CLI: cancel-capacity-reservation"
category: cli
audience: agent
tags: ["aws-cli"]
source_url: https://docs.aws.amazon.com/cli/latest/userguide/cli_ec2_code_examples.md
last_reviewed: 2026-11-25
verified_against: "AWS CLI v2 user guide snapshot 2026-11-25"
task: "Use Amazon EC2 examples using AWS CLI: cancel-capacity-reservation."
relates_to:
  - by-subject/aws-cli/cli/aws-cli-cli-latest-userguide-cli-ec2-code-examples.md
  - by-subject/aws-cli/cli/aws-cli-cli-latest-userguide-cli-ec2-code-examples-19.md
  - by-subject/aws-cli/cli/aws-cli-cli-latest-userguide-cli-ec2-code-examples-21.md
---

# Amazon EC2 examples using AWS CLI

> Source: https://docs.aws.amazon.com/cli/latest/userguide/cli_ec2_code_examples.md · Verified against: AWS CLI v2 user guide snapshot 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use Amazon EC2 examples using AWS CLI: cancel-capacity-reservation.

## cancel-capacity-reservation

<a name="ec2_CancelCapacityReservation_cli_topic"></a>

The following code example shows how to use cancel-capacity-reservation.

AWS CLI
To cancel a capacity reservation
The following cancel-capacity-reservation example cancels the specified capacity reservation.

```
aws ec2 cancel-capacity-reservation \
    --capacity-reservation-id {{cr-1234abcd56EXAMPLE}}
```
Output:

```
{
    "Return": true
}
```
For more information, see [Cancel a Capacity Reservation](https://docs.aws.amazon.com/AWSEC2/latest/UserGuide/capacity-reservations-release.html) in the *Amazon EC2 User Guide*.
+  For API details, see [CancelCapacityReservation](https://awscli.amazonaws.com/v2/documentation/api/latest/reference/ec2/cancel-capacity-reservation.html) in *AWS CLI Command Reference*.

## cancel-conversion-task

<a name="ec2_CancelConversionTask_cli_topic"></a>

The following code example shows how to use cancel-conversion-task.

AWS CLI
To cancel an active conversion of an instance or a volume
The following cancel-conversion-task example cancels the upload associated with the task ID import-i-fh95npoc.

```
aws ec2 cancel-conversion-task \
    --conversion-task-id {{import-i-fh95npoc}}
```
This command produces no output.
For more information, see [Import a VM as an EC2 instance using VM Import/Export](https://docs.aws.amazon.com/vm-import/latest/userguide/vmimport-instance-import.html) in the *VM Import/Export User Guide*.
+  For API details, see [CancelConversionTask](https://awscli.amazonaws.com/v2/documentation/api/latest/reference/ec2/cancel-conversion-task.html) in *AWS CLI Command Reference*.

## cancel-export-task

<a name="ec2_CancelExportTask_cli_topic"></a>

The following code example shows how to use cancel-export-task.

AWS CLI
To cancel an active export task
The following cancel-export-task example cancels an active export task with the task ID export-i-fgelt0i7.

```
aws ec2 cancel-export-task \
    --export-task-id {{export-i-fgelt0i7}}
```
This command produces no output.
For more information, see [Export an EC2 instance as a VM using VM Import/Export](https://docs.aws.amazon.com/vm-import/latest/userguide/vmexport.html) in the *VM Import/Export User Guide*.
+  For API details, see [CancelExportTask](https://awscli.amazonaws.com/v2/documentation/api/latest/reference/ec2/cancel-export-task.html) in *AWS CLI Command Reference*.

## cancel-image-launch-permission

<a name="ec2_CancelImageLaunchPermission_cli_topic"></a>

The following code example shows how to use cancel-image-launch-permission.

AWS CLI
To cancel having an AMI shared with your Amazon Web Services account
The following cancel-image-launch-permission example removes your account from the specified AMI's launch permissions.

```
aws ec2 cancel-image-launch-permission \
    --image-id {{ami-0123456789example}}
```
Output:

```
{
    "Return": true
}
```
For more information, see [Cancel having an AMI shared with your Amazon Web Services account](https://docs.aws.amazon.com/AWSEC2/latest/UserGuide/cancel-sharing-an-AMI.html#cancel-image-launch-permission) in the *Amazon EC2 User Guide*.
+  For API details, see [CancelImageLaunchPermission](https://awscli.amazonaws.com/v2/documentation/api/latest/reference/ec2/cancel-image-launch-permission.html) in *AWS CLI Command Reference*.

## cancel-import-task

<a name="ec2_CancelImportTask_cli_topic"></a>

The following code example shows how to use cancel-import-task.

AWS CLI
To cancel an import task
The following cancel-import-task example cancels the specified import image task.

```
aws ec2 cancel-import-task \
    --import-task-id {{import-ami-1234567890abcdef0}}
```
Output:

```
{
    "ImportTaskId": "import-ami-1234567890abcdef0",
    "PreviousState": "active",
    "State": "deleting"
}
```
For more information, see [Monitor an import image task](https://docs.aws.amazon.com/vm-import/latest/userguide/check-import-task-status.html) in the *VM Import/Export User Guide*.
+  For API details, see [CancelImportTask](https://awscli.amazonaws.com/v2/documentation/api/latest/reference/ec2/cancel-import-task.html) in *AWS CLI Command Reference*.
