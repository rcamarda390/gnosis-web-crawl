---
title: "Amazon EC2 examples using AWS CLI: modify-availability-zone-group"
category: cli
audience: agent
tags: ["aws-cli"]
source_url: https://docs.aws.amazon.com/cli/latest/userguide/cli_ec2_code_examples.md
last_reviewed: 2026-11-25
verified_against: "AWS CLI v2 user guide snapshot 2026-11-25"
task: "Use Amazon EC2 examples using AWS CLI: modify-availability-zone-group."
relates_to:
  - by-subject/aws-cli/cli/aws-cli-cli-latest-userguide-cli-ec2-code-examples.md
  - by-subject/aws-cli/cli/aws-cli-cli-latest-userguide-cli-ec2-code-examples-256.md
  - by-subject/aws-cli/cli/aws-cli-cli-latest-userguide-cli-ec2-code-examples-258.md
---

# Amazon EC2 examples using AWS CLI

> Source: https://docs.aws.amazon.com/cli/latest/userguide/cli_ec2_code_examples.md · Verified against: AWS CLI v2 user guide snapshot 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use Amazon EC2 examples using AWS CLI: modify-availability-zone-group.

## modify-availability-zone-group

<a name="ec2_ModifyAvailabilityZoneGroup_cli_topic"></a>

The following code example shows how to use modify-availability-zone-group.

AWS CLI
To enable a zone group
The following modify-availability-zone-group example enables the specified zone group.

```
aws ec2 modify-availability-zone-group \
    --group-name {{us-west-2-lax-1}} \
    --opt-in-status {{opted-in}}
```
Output:

```
{
    "Return": true
}
```
For more information, see [Regions and Zones](https://docs.aws.amazon.com/AWSEC2/latest/UserGuide/using-regions-availability-zones.html) in the *Amazon EC2 User Guide*.
+  For API details, see [ModifyAvailabilityZoneGroup](https://awscli.amazonaws.com/v2/documentation/api/latest/reference/ec2/modify-availability-zone-group.html) in *AWS CLI Command Reference*.

## modify-capacity-reservation-fleet

<a name="ec2_ModifyCapacityReservationFleet_cli_topic"></a>

The following code example shows how to use modify-capacity-reservation-fleet.

AWS CLI
Example 1: To modify the total target capacity of a Capacity Reservation Fleet
The following modify-capacity-reservation-fleet example modifies the total target capacity of the specified Capacity Reservation Fleet. When you modify the total target capacity of a Capacity Reservation Fleet, the Fleet automatically creates new Capacity Reservations, or modifies or cancels existing Capacity Reservations in the Fleet to meet the new total target capacity. You can't attempt additional modifications to a Fleet while it is in the modifying state.

```
aws ec2 modify-capacity-reservation-fleet \
    --capacity-reservation-fleet-id {{crf-01234567890abcedf}} \
    --total-target-capacity {{160}}
```
Output:

```
{
    "Return": true
}
```
Example 2: To modify the end date of a Capacity Reservation Fleet
The following modify-capacity-reservation-fleet example modifies the end date of the specified Capacity Reservation Fleet. When you modify the end date for the Fleet, the end dates for all of the individual Capacity Reservations are updated accordingly. You can't attempt additional modifications to a Fleet while it is in the modifying state.

```
aws ec2 modify-capacity-reservation-fleet \
    --capacity-reservation-fleet-id {{crf-01234567890abcedf}} \
    --end-date {{2022-07-04T23:59:59.000Z}}
```
Output:

```
{
    "Return": true
}
```
For more information about Capacity Reservation Fleets, see [Capacity Reservation Fleets](https://docs.aws.amazon.com/AWSEC2/latest/UserGuide/cr-fleets.html) in the *Amazon EC2 User Guide*.
+  For API details, see [ModifyCapacityReservationFleet](https://awscli.amazonaws.com/v2/documentation/api/latest/reference/ec2/modify-capacity-reservation-fleet.html) in *AWS CLI Command Reference*.
