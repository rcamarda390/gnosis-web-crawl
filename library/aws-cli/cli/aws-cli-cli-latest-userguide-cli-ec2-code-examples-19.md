---
title: "Amazon EC2 examples using AWS CLI: bundle-instance"
category: cli
audience: agent
tags: ["aws-cli"]
source_url: https://docs.aws.amazon.com/cli/latest/userguide/cli_ec2_code_examples.md
last_reviewed: 2026-11-25
verified_against: "AWS CLI v2 user guide snapshot 2026-11-25"
task: "Use Amazon EC2 examples using AWS CLI: bundle-instance."
relates_to:
  - by-subject/aws-cli/cli/aws-cli-cli-latest-userguide-cli-ec2-code-examples.md
  - by-subject/aws-cli/cli/aws-cli-cli-latest-userguide-cli-ec2-code-examples-18.md
  - by-subject/aws-cli/cli/aws-cli-cli-latest-userguide-cli-ec2-code-examples-20.md
---

# Amazon EC2 examples using AWS CLI

> Source: https://docs.aws.amazon.com/cli/latest/userguide/cli_ec2_code_examples.md · Verified against: AWS CLI v2 user guide snapshot 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use Amazon EC2 examples using AWS CLI: bundle-instance.

## bundle-instance

<a name="ec2_BundleInstance_cli_topic"></a>

The following code example shows how to use bundle-instance.

AWS CLI
To bundle an instance
The following bundle-instance example bundles instance i-1234567890abcdef0 to a bucket called amzn-s3-demo-bucket. Before you specify values for your access key IDs, review and follow the guidance in [Manage access keys for IAM users](https://docs.aws.amazon.com/IAM/latest/UserGuide/id_credentials_access-keys.html) in the *IAM User Guide*.

```
aws ec2 bundle-instance \
    --instance-id {{i-1234567890abcdef0}} \
    --bucket {{amzn-s3-demo-bucket}} \
    --prefix {{winami}} \
    --owner-akid {{AK12AJEXAMPLE}} \
    --owner-sak {{example123example}}
```
Output:

```
{
    "BundleTask": {
        "UpdateTime": "2015-09-15T13:30:35.000Z",
        "InstanceId": "i-1234567890abcdef0",
        "Storage": {
            "S3": {
                "Prefix": "winami",
                "Bucket": "amzn-s3-demo-bucket"
            }
        },
        "State": "pending",
        "StartTime": "2015-09-15T13:30:35.000Z",
        "BundleId": "bun-294e041f"
    }
}
```
For more information, see [AMI types and characteristics in Amazon EC2](https://docs.aws.amazon.com/AWSEC2/latest/UserGuide/ComponentsAMIs.html) in the *Amazon EC2 User Guide*.
+  For API details, see [BundleInstance](https://awscli.amazonaws.com/v2/documentation/api/latest/reference/ec2/bundle-instance.html) in *AWS CLI Command Reference*.

## cancel-bundle-task

<a name="ec2_CancelBundleTask_cli_topic"></a>

The following code example shows how to use cancel-bundle-task.

AWS CLI
To cancel a bundle task
The following cancel-bundle-task example cancels bundle task bun-2a4e041c.

```
aws ec2 cancel-bundle-task \
    --bundle-id {{bun-2a4e041c}}
```
Output:

```
{
    "BundleTask": {
        "UpdateTime": "2015-09-15T13:27:40.000Z",
        "InstanceId": "i-1234567890abcdef0",
        "Storage": {
            "S3": {
                "Prefix": "winami",
                "Bucket": "amzn-s3-demo-bucket"
            }
        },
        "State": "cancelling",
        "StartTime": "2015-09-15T13:24:35.000Z",
        "BundleId": "bun-2a4e041c"
    }
}
```
For more information, see [AMI types and characteristics in Amazon EC2](https://docs.aws.amazon.com/AWSEC2/latest/UserGuide/ComponentsAMIs.html) in the *Amazon EC2 User Guide*.
+  For API details, see [CancelBundleTask](https://awscli.amazonaws.com/v2/documentation/api/latest/reference/ec2/cancel-bundle-task.html) in *AWS CLI Command Reference*.

## cancel-capacity-reservation-fleets

<a name="ec2_CancelCapacityReservationFleets_cli_topic"></a>

The following code example shows how to use cancel-capacity-reservation-fleets.

AWS CLI
To cancel a Capacity Reservation Fleet
The following cancel-capacity-reservation-fleets example cancels the specified Capacity Reservation Fleet and the capacity it reserves. When you cancel a Fleet, its status changes to cancelled, and it can no longer create new Capacity Reservations. Additionally, all of the individual Capacity Reservations in the Fleet are cancelled, and the instances that were previously running in the reserved capacity continue to run normally in shared capacity.

```
aws ec2 cancel-capacity-reservation-fleets \
    --capacity-reservation-fleet-ids {{crf-abcdef01234567890}}
```
Output:

```
{
    "SuccessfulFleetCancellations": [
        {
            "CurrentFleetState": "cancelling",
            "PreviousFleetState": "active",
            "CapacityReservationFleetId": "crf-abcdef01234567890"
        }
    ],
    "FailedFleetCancellations": []
}
```
For more information about Capacity Reservation Fleets, see [Capacity Reservation Fleets](https://docs.aws.amazon.com/AWSEC2/latest/UserGuide/cr-fleets.html) in the *Amazon EC2 User Guide*.
+  For API details, see [CancelCapacityReservationFleets](https://awscli.amazonaws.com/v2/documentation/api/latest/reference/ec2/cancel-capacity-reservation-fleets.html) in *AWS CLI Command Reference*.
