---
title: "AWS Payment Cryptography examples using AWS CLI: start-key-usage"
category: cli
audience: agent
tags: ["aws-cli"]
source_url: https://docs.aws.amazon.com/cli/latest/userguide/cli_payment-cryptography_code_examples.md
last_reviewed: 2026-11-25
verified_against: "AWS CLI v2 user guide snapshot 2026-11-25"
task: "Use AWS Payment Cryptography examples using AWS CLI: start-key-usage."
relates_to:
  - by-subject/aws-cli/cli/aws-cli-cli-latest-userguide-cli-payment-cryptography-code-examples.md
  - by-subject/aws-cli/cli/aws-cli-cli-latest-userguide-cli-payment-cryptography-code-examples-11.md
  - by-subject/aws-cli/cli/aws-cli-cli-latest-userguide-cli-payment-cryptography-code-examples-13.md
---

# AWS Payment Cryptography examples using AWS CLI

> Source: https://docs.aws.amazon.com/cli/latest/userguide/cli_payment-cryptography_code_examples.md · Verified against: AWS CLI v2 user guide snapshot 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use AWS Payment Cryptography examples using AWS CLI: start-key-usage.

## start-key-usage

<a name="payment-cryptography_StartKeyUsage_cli_topic"></a>

The following code example shows how to use start-key-usage.

AWS CLI
To enable a key
The following start-key-usage example enables a key to be used.

```
aws payment-cryptography start-key-usage \
    --key-identifier {{arn:aws:payment-cryptography:us-west-2:123456789012:key/kwapwa6qaifllw2h}}
```
Output:

```
{
    "Key": {
        "CreateTimestamp": "1686800690",
        "Enabled": true,
        "Exportable": true,
        "KeyArn": "arn:aws:payment-cryptography:us-west-2:123456789012:key/alsuwfxug3pgy6xh",
        "KeyAttributes": {
            "KeyAlgorithm": "TDES_3KEY",
            "KeyClass": "SYMMETRIC_KEY",
            "KeyModesOfUse": {
                "Decrypt": true,
                "DeriveKey": false,
                "Encrypt": true,
                "Generate": false,
                "NoRestrictions": false,
                "Sign": false,
                "Unwrap": true,
                "Verify": false,
                "Wrap": true
            },
            "KeyUsage": "TR31_P1_PIN_GENERATION_KEY"
        },
        "KeyCheckValue": "369D",
        "KeyCheckValueAlgorithm": "ANSI_X9_24",
        "KeyOrigin": "AWS_PAYMENT_CRYPTOGRAPHY",
        "KeyState": "CREATE_COMPLETE",
        "UsageStartTimestamp": "1686800690"
    }
}
```
For more information, see [Enabling and disabling keys](https://docs.aws.amazon.com/payment-cryptography/latest/userguide/keys-enable-disable.html) in the *AWS Payment Cryptography User Guide*.
+  For API details, see [StartKeyUsage](https://awscli.amazonaws.com/v2/documentation/api/latest/reference/payment-cryptography/start-key-usage.html) in *AWS CLI Command Reference*.

## stop-key-usage

<a name="payment-cryptography_StopKeyUsage_cli_topic"></a>

The following code example shows how to use stop-key-usage.

AWS CLI
To disable a key
The following stop-key-usage example disables a key.

```
aws payment-cryptography stop-key-usage \
    --key-identifier {{arn:aws:payment-cryptography:us-west-2:123456789012:key/kwapwa6qaifllw2h}}
```
Output:

```
{
    "Key": {
        "CreateTimestamp": "1686800690",
        "Enabled": true,
        "Exportable": true,
        "KeyArn": "arn:aws:payment-cryptography:us-west-2:123456789012:key/alsuwfxug3pgy6xh",
        "KeyAttributes": {
            "KeyAlgorithm": "TDES_3KEY",
            "KeyClass": "SYMMETRIC_KEY",
            "KeyModesOfUse": {
                "Decrypt": true,
                "DeriveKey": false,
                "Encrypt": true,
                "Generate": false,
                "NoRestrictions": false,
                "Sign": false,
                "Unwrap": true,
                "Verify": false,
                "Wrap": true
            },
            "KeyUsage": "TR31_P1_PIN_GENERATION_KEY"
        },
        "KeyCheckValue": "369D",
        "KeyCheckValueAlgorithm": "ANSI_X9_24",
        "KeyOrigin": "AWS_PAYMENT_CRYPTOGRAPHY",
        "KeyState": "CREATE_COMPLETE",
        "UsageStartTimestamp": "1686800690"
    }
}
```
For more information, see [Enabling and disabling keys](https://docs.aws.amazon.com/payment-cryptography/latest/userguide/keys-enable-disable.html) in the *AWS Payment Cryptography User Guide*.
+  For API details, see [StopKeyUsage](https://awscli.amazonaws.com/v2/documentation/api/latest/reference/payment-cryptography/stop-key-usage.html) in *AWS CLI Command Reference*.
