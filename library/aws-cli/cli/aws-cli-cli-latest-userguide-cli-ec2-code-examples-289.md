---
title: "Amazon EC2 examples using AWS CLI: provision-ipam-pool-cidr"
category: cli
audience: agent
tags: ["aws-cli"]
source_url: https://docs.aws.amazon.com/cli/latest/userguide/cli_ec2_code_examples.md
last_reviewed: 2026-11-25
verified_against: "AWS CLI v2 user guide snapshot 2026-11-25"
task: "Use Amazon EC2 examples using AWS CLI: provision-ipam-pool-cidr."
relates_to:
  - by-subject/aws-cli/cli/aws-cli-cli-latest-userguide-cli-ec2-code-examples.md
  - by-subject/aws-cli/cli/aws-cli-cli-latest-userguide-cli-ec2-code-examples-288.md
  - by-subject/aws-cli/cli/aws-cli-cli-latest-userguide-cli-ec2-code-examples-290.md
---

# Amazon EC2 examples using AWS CLI

> Source: https://docs.aws.amazon.com/cli/latest/userguide/cli_ec2_code_examples.md · Verified against: AWS CLI v2 user guide snapshot 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use Amazon EC2 examples using AWS CLI: provision-ipam-pool-cidr.

## provision-ipam-pool-cidr

<a name="ec2_ProvisionIpamPoolCidr_cli_topic"></a>

The following code example shows how to use provision-ipam-pool-cidr.

AWS CLI
To provision a CIDR to an IPAM pool
The following provision-ipam-pool-cidr example provisions a CIDR to an IPAM pool.
For Linux, use the following command.

```
aws ec2 provision-ipam-pool-cidr \
    --ipam-pool-id {{ipam-pool-0533048da7d823723}} \
    --cidr {{10.0.0.0/24}}
```
For Windows, use the following command.

```
aws ec2 provision-ipam-pool-cidr {{^}}
    --ipam-pool-id {{ipam-pool-0533048da7d823723}} {{^}}
    --cidr {{10.0.0.0/24}}
```
Output:

```
{
    "IpamPoolCidr": {
        "Cidr": "10.0.0.0/24",
        "State": "pending-provision"
    }
}
```
For more information, see [Provision CIDRs to a pool](https://docs.aws.amazon.com/vpc/latest/ipam/prov-cidr-ipam.html) in the *Amazon VPC IPAM User Guide*.
+  For API details, see [ProvisionIpamPoolCidr](https://awscli.amazonaws.com/v2/documentation/api/latest/reference/ec2/provision-ipam-pool-cidr.html) in *AWS CLI Command Reference*.

## purchase-host-reservation

<a name="ec2_PurchaseHostReservation_cli_topic"></a>

The following code example shows how to use purchase-host-reservation.

AWS CLI
To purchase a Dedicated Host Reservation
The following purchase-host-reservation example purchases the specified Dedicated Host Reservation offering for the specified Dedicated Host in your account.

```
aws ec2 purchase-host-reservation \
    --offering-id {{hro-03f707bf363b6b324}} \
    --host-id-set {{h-013abcd2a00cbd123}}
```
Output:

```
{
    "TotalHourlyPrice": "1.499",
    "Purchase": [
        {
            "HourlyPrice": "1.499",
            "InstanceFamily": "m4",
            "PaymentOption": "NoUpfront",
            "HostIdSet": [
                "h-013abcd2a00cbd123"
            ],
            "HostReservationId": "hr-0d418a3a4ffc669ae",
            "UpfrontPrice": "0.000",
            "Duration": 31536000
        }
    ],
    "TotalUpfrontPrice": "0.000"
}
```
For more information, see [Amazon EC2 Dedicated Host pricing and billing](https://docs.aws.amazon.com/AWSEC2/latest/UserGuide/dedicated-hosts-billing.html#dedicated-host-reservations) in the *Amazon EC2 User Guide*.
+  For API details, see [PurchaseHostReservation](https://awscli.amazonaws.com/v2/documentation/api/latest/reference/ec2/purchase-host-reservation.html) in *AWS CLI Command Reference*.

## purchase-reserved-instances-offering

<a name="ec2_PurchaseReservedInstancesOffering_cli_topic"></a>

The following code example shows how to use purchase-reserved-instances-offering.

AWS CLI
To purchase a Reserved Instance offering
The following purchase-reserved-instances-offering example purchases a Reserved Instances offering, specifying an offering ID and instance count.

```
aws ec2 purchase-reserved-instances-offering \
    --reserved-instances-offering-id {{a1b2c3d4-5678-90ab-cdef-EXAMPLE11111}} \
    --instance-count {{3}}
```
Output:

```
{
    "ReservedInstancesId": "a1b2c3d4-5678-90ab-cdef-EXAMPLE22222"
}
```
For more information, see [Buy Reserved Instances for Amazon EC2](https://docs.aws.amazon.com/AWSEC2/latest/UserGuide/ri-market-concepts-buying.html) in the *Amazon EC2 User Guide*.
+  For API details, see [PurchaseReservedInstancesOffering](https://awscli.amazonaws.com/v2/documentation/api/latest/reference/ec2/purchase-reserved-instances-offering.html) in *AWS CLI Command Reference*.
