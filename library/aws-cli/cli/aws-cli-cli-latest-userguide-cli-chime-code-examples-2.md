---
title: "Amazon Chime examples using AWS CLI: batch-delete-phone-number"
category: cli
audience: agent
tags: ["aws-cli"]
source_url: https://docs.aws.amazon.com/cli/latest/userguide/cli_chime_code_examples.md
last_reviewed: 2026-11-25
verified_against: "AWS CLI v2 user guide snapshot 2026-11-25"
task: "Use Amazon Chime examples using AWS CLI: batch-delete-phone-number."
relates_to:
  - by-subject/aws-cli/cli/aws-cli-cli-latest-userguide-cli-chime-code-examples.md
  - by-subject/aws-cli/cli/aws-cli-cli-latest-userguide-cli-chime-code-examples-3.md
---

# Amazon Chime examples using AWS CLI

> Source: https://docs.aws.amazon.com/cli/latest/userguide/cli_chime_code_examples.md · Verified against: AWS CLI v2 user guide snapshot 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use Amazon Chime examples using AWS CLI: batch-delete-phone-number.

## batch-delete-phone-number

<a name="chime_BatchDeletePhoneNumber_cli_topic"></a>

The following code example shows how to use batch-delete-phone-number.

AWS CLI
To delete multiple phone numbers
The following batch-delete-phone-number example deletes all of the specified phone numbers.

```
aws chime batch-delete-phone-number \
    --phone-number-ids {{"%2B12065550100"}} {{"%2B12065550101"}}
```
This command produces no output. Output:

```
{
    "PhoneNumberErrors": []
}
```
For more information, see [Working with Phone Numbers](https://docs.aws.amazon.com/chime/latest/ag/phone-numbers.html) in the *Amazon Chime Administration Guide*.
+  For API details, see [BatchDeletePhoneNumber](https://awscli.amazonaws.com/v2/documentation/api/latest/reference/chime/batch-delete-phone-number.html) in *AWS CLI Command Reference*.

## batch-suspend-user

<a name="chime_BatchSuspendUser_cli_topic"></a>

The following code example shows how to use batch-suspend-user.

AWS CLI
To suspend multiple users
The following batch-suspend-user example suspends the listed users from the specified Amazon Chime account.

```
aws chime batch-suspend-user \
    --account-id {{a1b2c3d4-5678-90ab-cdef-EXAMPLE11111}} \
    --user-id-list {{"a1b2c3d4-5678-90ab-cdef-EXAMPLE22222"}} {{"a1b2c3d4-5678-90ab-cdef-EXAMPLE33333"}} {{"a1b2c3d4-5678-90ab-cdef-EXAMPLE44444"}}
```
Output:

```
{
    "UserErrors": []
}
```
For more information, see [Managing user permissions and access](https://docs.aws.amazon.com/chime/latest/ag/manage-access.html) in the *Amazon Chime Administration Guide*.
+  For API details, see [BatchSuspendUser](https://awscli.amazonaws.com/v2/documentation/api/latest/reference/chime/batch-suspend-user.html) in *AWS CLI Command Reference*.

## batch-unsuspend-user

<a name="chime_BatchUnsuspendUser_cli_topic"></a>

The following code example shows how to use batch-unsuspend-user.

AWS CLI
To unsuspend multiple users
The following batch-unsuspend-user example removes any previous suspension for the listed users on the specified Amazon Chime account.

```
aws chime batch-unsuspend-user \
    --account-id {{a1b2c3d4-5678-90ab-cdef-EXAMPLE11111}} \
    --user-id-list {{"a1b2c3d4-5678-90ab-cdef-EXAMPLE22222"}} {{"a1b2c3d4-5678-90ab-cdef-EXAMPLE33333"}} {{"a1b2c3d4-5678-90ab-cdef-EXAMPLE44444"}}
```
Output:

```
{
    "UserErrors": []
}
```
For more information, see [Managing user permissions and access](https://docs.aws.amazon.com/chime/latest/ag/manage-access.html) in the *Amazon Chime Administration Guide*.
+  For API details, see [BatchUnsuspendUser](https://awscli.amazonaws.com/v2/documentation/api/latest/reference/chime/batch-unsuspend-user.html) in *AWS CLI Command Reference*.

## batch-update-phone-number

<a name="chime_BatchUpdatePhoneNumber_cli_topic"></a>

The following code example shows how to use batch-update-phone-number.

AWS CLI
Example 1: To update several phone number product types at the same time
The following batch-update-phone-number example updates the product types for all of the specified phone numbers.

```
aws chime batch-update-phone-number \
    --update-phone-number-request-items {{PhoneNumberId=%2B12065550100,ProductType=BusinessCalling}} {{PhoneNumberId=%2B12065550101,ProductType=BusinessCalling}}
```
Output:

```
{
    "PhoneNumberErrors": []
}
```
Example 2: To update several phone number calling names at the same time
The following batch-update-phone-number example updates the calling names for all of the specified phone numbers.

```
aws chime batch-update-phone-number \
    --update-phone-number-request-items {{PhoneNumberId=%2B14013143874,CallingName=phonenumber1}} {{PhoneNumberId=%2B14013144061,CallingName=phonenumber2}}
```
Output:

```
{
    "PhoneNumberErrors": []
}
```
For more information, see [Working with Phone Numbers](https://docs.aws.amazon.com/chime/latest/ag/phone-numbers.html) in the *Amazon Chime Administration Guide*.
+  For API details, see [BatchUpdatePhoneNumber](https://awscli.amazonaws.com/v2/documentation/api/latest/reference/chime/batch-update-phone-number.html) in *AWS CLI Command Reference*.
