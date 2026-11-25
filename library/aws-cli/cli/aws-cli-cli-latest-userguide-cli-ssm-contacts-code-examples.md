---
title: "Incident Manager Contacts examples using AWS CLI"
category: cli
audience: agent
tags: ["aws-cli"]
source_url: https://docs.aws.amazon.com/cli/latest/userguide/cli_ssm-contacts_code_examples.md
last_reviewed: 2026-11-25
verified_against: "AWS CLI v2 user guide snapshot 2026-11-25"
task: "Use Incident Manager Contacts examples using AWS CLI."
relates_to:
  - by-subject/aws-cli/cli/aws-cli-cli-latest-userguide-cli-ssm-contacts-code-examples-2.md
---

# Incident Manager Contacts examples using AWS CLI

> Source: https://docs.aws.amazon.com/cli/latest/userguide/cli_ssm-contacts_code_examples.md · Verified against: AWS CLI v2 user guide snapshot 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use Incident Manager Contacts examples using AWS CLI.

The following code examples show you how to perform actions and implement common scenarios by using the AWS Command Line Interface with Incident Manager Contacts.

*Actions* are code excerpts from larger programs and must be run in context. While actions show you how to call individual service functions, you can see actions in context in their related scenarios.

Each example includes a link to the complete source code, where you can find instructions on how to set up and run the code in context.

Topics
+ Actions

## Actions

<a name="actions"></a>

## accept-page

<a name="ssm-contacts_AcceptPage_cli_topic"></a>

The following code example shows how to use accept-page.

AWS CLI
To accept a page during and engagement
The following accept-page example uses an accept code sent to the contact channel to accept a page.

```
aws ssm-contacts accept-page \
    --page-id {{"arn:aws:ssm-contacts:us-west-2:123456789012:page/akuam/a1b2c3d4-5678-90ab-cdef-EXAMPLE11111"}} \
    --accept-type {{READ}} \
    --accept-code {{425440}}
```
This command produces no output.
For more information, see [Contacts](https://docs.aws.amazon.com/incident-manager/latest/userguide/contacts.html) in the *Incident Manager User Guide*.
+  For API details, see [AcceptPage](https://awscli.amazonaws.com/v2/documentation/api/latest/reference/ssm-contacts/accept-page.html) in *AWS CLI Command Reference*.

## activate-contact-channel

<a name="ssm-contacts_ActivateContactChannel_cli_topic"></a>

The following code example shows how to use activate-contact-channel.

AWS CLI
To activate a contact's contact channel
The following activate-contact-channel example activates a contact channel and makes it usable as part of an incident.

```
aws ssm-contacts activate-contact-channel \
    --contact-channel-id {{"arn:aws:ssm-contacts:us-west-2:123456789012:contact-channel/akuam/a1b2c3d4-5678-90ab-cdef-EXAMPLE11111"}} \
    --activation-code {{"466136"}}
```
This command produces no output.
For more information, see [Contacts](https://docs.aws.amazon.com/incident-manager/latest/userguide/contacts.html) in the *Incident Manager User Guide*.
+  For API details, see [ActivateContactChannel](https://awscli.amazonaws.com/v2/documentation/api/latest/reference/ssm-contacts/activate-contact-channel.html) in *AWS CLI Command Reference*.

## create-contact-channel

<a name="ssm-contacts_CreateContactChannel_cli_topic"></a>

The following code example shows how to use create-contact-channel.

AWS CLI
To create a contact channel
The following create-contact-channel example creates a contact channel of type SMS for the contact Akua Mansa. Contact channels can be created of type SMS, EMAIL, or VOICE.

```
aws ssm-contacts create-contact-channel \
    --contact-id {{"arn:aws:ssm-contacts:us-west-2:123456789012:contact/akuam"}} \
    --name {{"akuas sms-test"}} \
    --type {{SMS}} \
    --delivery-address '{{{"SimpleAddress": "+15005550199"}}}'
```
Output:

```
{
    "ContactChannelArn": "arn:aws:ssm-contacts:us-west-2:123456789012:contact-channel/akuam/a1b2c3d4-5678-90ab-cdef-EXAMPLE11111"
}
```
For more information, see [Contacts](https://docs.aws.amazon.com/incident-manager/latest/userguide/contacts.html) in the *Incident Manager User Guide*.
+  For API details, see [CreateContactChannel](https://awscli.amazonaws.com/v2/documentation/api/latest/reference/ssm-contacts/create-contact-channel.html) in *AWS CLI Command Reference*.
