---
title: "AWS Payment Cryptography examples using AWS CLI: tag-resource"
category: cli
audience: agent
tags: ["aws-cli"]
source_url: https://docs.aws.amazon.com/cli/latest/userguide/cli_payment-cryptography_code_examples.md
last_reviewed: 2026-11-25
verified_against: "AWS CLI v2 user guide snapshot 2026-11-25"
task: "Use AWS Payment Cryptography examples using AWS CLI: tag-resource."
relates_to:
  - by-subject/aws-cli/cli/aws-cli-cli-latest-userguide-cli-payment-cryptography-code-examples.md
  - by-subject/aws-cli/cli/aws-cli-cli-latest-userguide-cli-payment-cryptography-code-examples-12.md
---

# AWS Payment Cryptography examples using AWS CLI

> Source: https://docs.aws.amazon.com/cli/latest/userguide/cli_payment-cryptography_code_examples.md · Verified against: AWS CLI v2 user guide snapshot 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use AWS Payment Cryptography examples using AWS CLI: tag-resource.

## tag-resource

<a name="payment-cryptography_TagResource_cli_topic"></a>

The following code example shows how to use tag-resource.

AWS CLI
To tag a key
The following tag-resource example tags a key.

```
aws payment-cryptography tag-resource \
    --resource-arn {{arn:aws:payment-cryptography:us-west-2:123456789012:key/kwapwa6qaifllw2h}} \
    --tags {{Key=sampleTag,Value=sampleValue}}
```
This command produces no output.
For more information, see [Managing key tags](https://docs.aws.amazon.com/payment-cryptography/latest/userguide/manage-tags-api.html) in the *AWS Payment Cryptography User Guide*.
+  For API details, see [TagResource](https://awscli.amazonaws.com/v2/documentation/api/latest/reference/payment-cryptography/tag-resource.html) in *AWS CLI Command Reference*.

## untag-resource

<a name="payment-cryptography_UntagResource_cli_topic"></a>

The following code example shows how to use untag-resource.

AWS CLI
To remove a tag from a key
The following untag-resource example removes a tag from a key.

```
aws payment-cryptography untag-resource \
    --resource-arn {{arn:aws:payment-cryptography:us-west-2:123456789012:key/kwapwa6qaifllw2h}} \
    --tag-keys {{sampleTag}}
```
This command produces no output.
For more information, see [Managing key tags](https://docs.aws.amazon.com/payment-cryptography/latest/userguide/manage-tags-api.html) in the *AWS Payment Cryptography User Guide*.
+  For API details, see [UntagResource](https://awscli.amazonaws.com/v2/documentation/api/latest/reference/payment-cryptography/untag-resource.html) in *AWS CLI Command Reference*.

## update-alias

<a name="payment-cryptography_UpdateAlias_cli_topic"></a>

The following code example shows how to use update-alias.

AWS CLI
To update an alias
The following update-alias example associates the alias with a different key.

```
aws payment-cryptography update-alias \
    --alias-name {{alias/sampleAlias1}} \
    --key-arn {{arn:aws:payment-cryptography:us-west-2:123456789012:key/tqv5yij6wtxx64pi}}
```
Output:

```
{
    "Alias": {
        "AliasName": "alias/sampleAlias1",
        "KeyArn": "arn:aws:payment-cryptography:us-west-2:123456789012:key/tqv5yij6wtxx64pi "
    }
}
```
For more information, see [About aliases](https://docs.aws.amazon.com/payment-cryptography/latest/userguide/alias-about.html) in the *AWS Payment Cryptography User Guide*.
+  For API details, see [UpdateAlias](https://awscli.amazonaws.com/v2/documentation/api/latest/reference/payment-cryptography/update-alias.html) in *AWS CLI Command Reference*.
