---
title: "Amazon EC2 examples using AWS CLI"
category: cli
audience: agent
tags: ["aws-cli"]
source_url: https://docs.aws.amazon.com/cli/latest/userguide/cli_ec2_code_examples.md
last_reviewed: 2026-11-25
verified_against: "AWS CLI v2 user guide snapshot 2026-11-25"
task: "Use Amazon EC2 examples using AWS CLI."
relates_to:
  - by-subject/aws-cli/cli/aws-cli-cli-latest-userguide-cli-ec2-code-examples-2.md
---

# Amazon EC2 examples using AWS CLI

> Source: https://docs.aws.amazon.com/cli/latest/userguide/cli_ec2_code_examples.md · Verified against: AWS CLI v2 user guide snapshot 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use Amazon EC2 examples using AWS CLI.

The following code examples show you how to perform actions and implement common scenarios by using the AWS Command Line Interface with Amazon EC2.

*Actions* are code excerpts from larger programs and must be run in context. While actions show you how to call individual service functions, you can see actions in context in their related scenarios.

Each example includes a link to the complete source code, where you can find instructions on how to set up and run the code in context.

Topics
+ Actions

## Actions

<a name="actions"></a>

## accept-address-transfer

<a name="ec2_AcceptAddressTransfer_cli_topic"></a>

The following code example shows how to use accept-address-transfer.

AWS CLI
To accept an Elastic IP address transferred to your account
The following accept-address-transfer example accepts the transfer of the specified Elastic IP address to your account.

```
aws ec2 accept-address-transfer \
    --address {{100.21.184.216}}
```
Output:

```
{
    "AddressTransfer": {
        "PublicIp": "100.21.184.216",
        "AllocationId": "eipalloc-09ad461b0d03f6aaf",
        "TransferAccountId": "123456789012",
        "TransferOfferExpirationTimestamp": "2023-02-22T20:51:10.000Z",
        "TransferOfferAcceptedTimestamp": "2023-02-22T22:52:54.000Z",
        "AddressTransferStatus": "accepted"
    }
}
```
For more information, see [Transfer Elastic IP addresses](https://docs.aws.amazon.com/vpc/latest/userguide/WorkWithEIPs.html#transfer-EIPs-intro) in the *Amazon VPC User Guide*.
+  For API details, see [AcceptAddressTransfer](https://awscli.amazonaws.com/v2/documentation/api/latest/reference/ec2/accept-address-transfer.html) in *AWS CLI Command Reference*.

## accept-reserved-instances-exchange-quote

<a name="ec2_AcceptReservedInstancesExchangeQuote_cli_topic"></a>

The following code example shows how to use accept-reserved-instances-exchange-quote.

AWS CLI
To perform a Convertible Reserved Instance exchange
The following accept-reserved-instances-exchange-quote example performs an exchange of the specified Convertible Reserved Instances.

```
aws ec2 accept-reserved-instances-exchange-quote \
    --reserved-instance-ids {{a1b2c3d4-5678-90ab-cdef-EXAMPLE11111}} \
    --target-configurations {{OfferingId=a1b2c3d4-5678-90ab-cdef-EXAMPLE22222}}
```
Output:

```
{
    "ExchangeId": "riex-e68ed3c1-8bc8-4c17-af77-811afexample"
}
```
For more information, see [Exchange Convertible Reserved Instances](https://docs.aws.amazon.com/AWSEC2/latest/UserGuide/ri-convertible-exchange.html) in the *Amazon EC2 User Guide*.
+  For API details, see [AcceptReservedInstancesExchangeQuote](https://awscli.amazonaws.com/v2/documentation/api/latest/reference/ec2/accept-reserved-instances-exchange-quote.html) in *AWS CLI Command Reference*.
