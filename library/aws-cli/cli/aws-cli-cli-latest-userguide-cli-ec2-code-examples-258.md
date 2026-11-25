---
title: "Amazon EC2 examples using AWS CLI: modify-capacity-reservation"
category: cli
audience: agent
tags: ["aws-cli"]
source_url: https://docs.aws.amazon.com/cli/latest/userguide/cli_ec2_code_examples.md
last_reviewed: 2026-11-25
verified_against: "AWS CLI v2 user guide snapshot 2026-11-25"
task: "Use Amazon EC2 examples using AWS CLI: modify-capacity-reservation."
relates_to:
  - by-subject/aws-cli/cli/aws-cli-cli-latest-userguide-cli-ec2-code-examples.md
  - by-subject/aws-cli/cli/aws-cli-cli-latest-userguide-cli-ec2-code-examples-257.md
  - by-subject/aws-cli/cli/aws-cli-cli-latest-userguide-cli-ec2-code-examples-259.md
---

# Amazon EC2 examples using AWS CLI

> Source: https://docs.aws.amazon.com/cli/latest/userguide/cli_ec2_code_examples.md · Verified against: AWS CLI v2 user guide snapshot 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use Amazon EC2 examples using AWS CLI: modify-capacity-reservation.

## modify-capacity-reservation

<a name="ec2_ModifyCapacityReservation_cli_topic"></a>

The following code example shows how to use modify-capacity-reservation.

AWS CLI
Example 1: To change the number of instances reserved by an existing capacity reservation
The following modify-capacity-reservation example changes the number of instances for which the capacity reservation reserves capacity.

```
aws ec2 modify-capacity-reservation \
    --capacity-reservation-id {{cr-1234abcd56EXAMPLE}} \
    --instance-count {{5}}
```
Output:

```
{
    "Return": true
}
```
For more information, see [Modify a Capacity Reservation](https://docs.aws.amazon.com/AWSEC2/latest/UserGuide/capacity-reservations-modify.html) in the *Amazon EC2 User Guide*.
Example 2: To change the end date and time for an existing capacity reservation
The following modify-capacity-reservation example modifies an existing capacity reservation to end at the specified date and time.

```
aws ec2 modify-capacity-reservation \
    --capacity-reservation-id {{cr-1234abcd56EXAMPLE}} \
    --end-date-type {{limited}} \
    --end-date {{2019-08-31T23:59:59Z}}
```
Output:

```
{
    "Return": true
}
```
For more information, see [Modify a Capacity Reservation](https://docs.aws.amazon.com/AWSEC2/latest/UserGuide/capacity-reservations-modify.html) in the *Amazon EC2 User Guide*.
+  For API details, see [ModifyCapacityReservation](https://awscli.amazonaws.com/v2/documentation/api/latest/reference/ec2/modify-capacity-reservation.html) in *AWS CLI Command Reference*.

## modify-client-vpn-endpoint

<a name="ec2_ModifyClientVpnEndpoint_cli_topic"></a>

The following code example shows how to use modify-client-vpn-endpoint.

AWS CLI
To modify a Client VPN endpoint
The following modify-client-vpn-endpoint example enables client connection logging for the specified Client VPN endpoint.

```
aws ec2 modify-client-vpn-endpoint \
    --client-vpn-endpoint-id {{cvpn-endpoint-123456789012abcde}} \
    --connection-log-options {{Enabled=true,CloudwatchLogGroup=ClientVPNLogs}}
```
Output:

```
{
    "Return": true
}
```
For more information, see [Client VPN Endpoints](https://docs.aws.amazon.com/vpn/latest/clientvpn-admin/cvpn-working-endpoints.html) in the *AWS Client VPN Administrator Guide*.
+  For API details, see [ModifyClientVpnEndpoint](https://awscli.amazonaws.com/v2/documentation/api/latest/reference/ec2/modify-client-vpn-endpoint.html) in *AWS CLI Command Reference*.

## modify-default-credit-specification

<a name="ec2_ModifyDefaultCreditSpecification_cli_topic"></a>

The following code example shows how to use modify-default-credit-specification.

AWS CLI
To modify the default credit option
The following modify-default-credit-specification example modifies the default credit option for T2 instances.

```
aws ec2 modify-default-credit-specification \
    --instance-family {{t2}} \
    --cpu-credits {{unlimited}}
```
Output:

```
{
    "InstanceFamilyCreditSpecification": {
        "InstanceFamily": "t2",
        "CpuCredits": "unlimited"
    }
}
```
For more information, see [Configure burstable performance instances](https://docs.aws.amazon.com/AWSEC2/latest/UserGuide/burstable-performance-instances-how-to.html) in the *Amazon EC2 User Guide*.
+  For API details, see [ModifyDefaultCreditSpecification](https://awscli.amazonaws.com/v2/documentation/api/latest/reference/ec2/modify-default-credit-specification.html) in *AWS CLI Command Reference*.
