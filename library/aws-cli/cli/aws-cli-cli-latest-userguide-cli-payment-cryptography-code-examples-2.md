---
title: "AWS Payment Cryptography examples using AWS CLI: delete-key"
category: cli
audience: agent
tags: ["aws-cli"]
source_url: https://docs.aws.amazon.com/cli/latest/userguide/cli_payment-cryptography_code_examples.md
last_reviewed: 2026-11-25
verified_against: "AWS CLI v2 user guide snapshot 2026-11-25"
task: "Use AWS Payment Cryptography examples using AWS CLI: delete-key."
relates_to:
  - by-subject/aws-cli/cli/aws-cli-cli-latest-userguide-cli-payment-cryptography-code-examples.md
  - by-subject/aws-cli/cli/aws-cli-cli-latest-userguide-cli-payment-cryptography-code-examples-3.md
---

# AWS Payment Cryptography examples using AWS CLI

> Source: https://docs.aws.amazon.com/cli/latest/userguide/cli_payment-cryptography_code_examples.md · Verified against: AWS CLI v2 user guide snapshot 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use AWS Payment Cryptography examples using AWS CLI: delete-key.

## delete-key

<a name="payment-cryptography_DeleteKey_cli_topic"></a>

The following code example shows how to use delete-key.

AWS CLI
To delete a key
The following delete-key example schedules a key for deletion after 7 days, which is the default waiting period.

```
aws payment-cryptography delete-key \
    --key-identifier {{arn:aws:payment-cryptography:us-west-2:123456789012:key/kwapwa6qaifllw2h}}
```
Output:

```
{
    "Key": {
        "CreateTimestamp": "1686801198",
        "DeletePendingTimestamp": "1687405998",
        "Enabled": true,
        "Exportable": true,
        "KeyArn": "arn:aws:payment-cryptography:us-west-2:123456789012:key/kwapwa6qaifllw2h",
        "KeyAttributes": {
            "KeyAlgorithm": "TDES_2KEY",
            "KeyClass": "SYMMETRIC_KEY",
            "KeyModesOfUse": {
                "Decrypt": false,
                "DeriveKey": false,
                "Encrypt": false,
                "Generate": true,
                "NoRestrictions": false,
                "Sign": false,
                "Unwrap": false,
                "Verify": true,
                "Wrap": false
            },
            "KeyUsage": "TR31_C0_CARD_VERIFICATION_KEY"
        },
        "KeyCheckValue": "F2E50F",
        "KeyCheckValueAlgorithm": "ANSI_X9_24",
        "KeyOrigin": "AWS_PAYMENT_CRYPTOGRAPHY",
        "KeyState": "DELETE_PENDING",
        "UsageStartTimestamp": "1686801190"
    }
}
```
For more information, see [Deleting keys](https://docs.aws.amazon.com/payment-cryptography/latest/userguide/keys-deleting.html) in the *AWS Payment Cryptography User Guide*.
+  For API details, see [DeleteKey](https://awscli.amazonaws.com/v2/documentation/api/latest/reference/payment-cryptography/delete-key.html) in *AWS CLI Command Reference*.

## export-key

<a name="payment-cryptography_ExportKey_cli_topic"></a>

The following code example shows how to use export-key.

AWS CLI
To export a key
The following export-key example exports a key.

```
aws payment-cryptography export-key \
    --export-key-identifier {{arn:aws:payment-cryptography:us-west-2:123456789012:key/lco3w6agsk7zgu2l}} \
    --key-material {{file://key-material.json}}
```
Contents of key-material.json:
