---
title: "Amazon Chime examples using AWS CLI: list-phone-number-orders"
category: cli
audience: agent
tags: ["aws-cli"]
source_url: https://docs.aws.amazon.com/cli/latest/userguide/cli_chime_code_examples.md
last_reviewed: 2026-11-25
verified_against: "AWS CLI v2 user guide snapshot 2026-11-25"
task: "Use Amazon Chime examples using AWS CLI: list-phone-number-orders."
relates_to:
  - by-subject/aws-cli/cli/aws-cli-cli-latest-userguide-cli-chime-code-examples.md
  - by-subject/aws-cli/cli/aws-cli-cli-latest-userguide-cli-chime-code-examples-10.md
  - by-subject/aws-cli/cli/aws-cli-cli-latest-userguide-cli-chime-code-examples-12.md
---

# Amazon Chime examples using AWS CLI

> Source: https://docs.aws.amazon.com/cli/latest/userguide/cli_chime_code_examples.md · Verified against: AWS CLI v2 user guide snapshot 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use Amazon Chime examples using AWS CLI: list-phone-number-orders.

## list-phone-number-orders

<a name="chime_ListPhoneNumberOrders_cli_topic"></a>

The following code example shows how to use list-phone-number-orders.

AWS CLI
To list phone number orders
The following list-phone-number-orders example lists the phone number orders associated with the Amazon Chime administrator's account.

```
aws chime list-phone-number-orders
```
Output:

## list-phone-number-orders (cont. 1)

```
{
    "PhoneNumberOrders": [
        {
            "PhoneNumberOrderId": "a1b2c3d4-5678-90ab-cdef-EXAMPLE11111",
            "ProductType": "VoiceConnector",
            "Status": "Partial",
            "OrderedPhoneNumbers": [
                {
                    "E164PhoneNumber": "+12065550100",
                    "Status": "Acquired"
                },
                {
                    "E164PhoneNumber": "+12065550101",
                    "Status": "Acquired"
                },
                {
                    "E164PhoneNumber": "+12065550102",
                    "Status": "Failed"
                }
            ],
            "CreatedTimestamp": "2019-08-09T21:35:21.427Z",
            "UpdatedTimestamp": "2019-08-09T21:35:31.926Z"
        },
        {
            "PhoneNumberOrderId": "a1b2c3d4-5678-90ab-cdef-EXAMPLE22222",
            "ProductType": "BusinessCalling",
            "Status": "Partial",
            "OrderedPhoneNumbers": [
                {
                    "E164PhoneNumber": "+12065550103",
                    "Status": "Acquired"
                },
                {
                    "E164PhoneNumber": "+12065550104",
                    "Status": "Acquired"
                },
                {
                    "E164PhoneNumber": "+12065550105",
                    "Status": "Failed"
                }
            ],
            "CreatedTimestamp": "2019-08-09T21:35:21.427Z",
            "UpdatedTimestamp": "2019-08-09T21:35:31.926Z"
        }
    ]
}
```
For more information, see [Working with Phone Numbers](https://docs.aws.amazon.com/chime/latest/ag/phone-numbers.html) in the *Amazon Chime Administration Guide*.
+  For API details, see [ListPhoneNumberOrders](https://awscli.amazonaws.com/v2/documentation/api/latest/reference/chime/list-phone-number-orders.html) in *AWS CLI Command Reference*.

## list-phone-numbers

<a name="chime_ListPhoneNumbers_cli_topic"></a>

The following code example shows how to use list-phone-numbers.

AWS CLI
To list phone numbers for an Amazon Chime account
The following list-phone-numbers example lists the phone numbers associated with the administrator's Amazon Chime account.

```
aws chime list-phone-numbers
```
This command produces no output. Output:
