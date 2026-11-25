---
title: "Incident Manager Contacts examples using AWS CLI: tag-resource"
category: cli
audience: agent
tags: ["aws-cli"]
source_url: https://docs.aws.amazon.com/cli/latest/userguide/cli_ssm-contacts_code_examples.md
last_reviewed: 2026-11-25
verified_against: "AWS CLI v2 user guide snapshot 2026-11-25"
task: "Use Incident Manager Contacts examples using AWS CLI: tag-resource."
relates_to:
  - by-subject/aws-cli/cli/aws-cli-cli-latest-userguide-cli-ssm-contacts-code-examples.md
  - by-subject/aws-cli/cli/aws-cli-cli-latest-userguide-cli-ssm-contacts-code-examples-9.md
---

# Incident Manager Contacts examples using AWS CLI

> Source: https://docs.aws.amazon.com/cli/latest/userguide/cli_ssm-contacts_code_examples.md · Verified against: AWS CLI v2 user guide snapshot 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use Incident Manager Contacts examples using AWS CLI: tag-resource.

## tag-resource

<a name="ssm-contacts_TagResource_cli_topic"></a>

The following code example shows how to use tag-resource.

AWS CLI
To tag a contact
The following tag-resource example tags a specified contact with the provided tag key value pair.

```
aws ssm-contacts tag-resource \
    --resource-arn {{"arn:aws:ssm-contacts:us-west-2:123456789012:contact/akuam"}} \
    --tags '{{[{"Key":"group1","Value":"1"}]}}'
```
This command produces no output.
For more information, see [Tagging](https://docs.aws.amazon.com/incident-manager/latest/userguide/tagging.html) in the *Incident Manager User Guide*.
+  For API details, see [TagResource](https://awscli.amazonaws.com/v2/documentation/api/latest/reference/ssm-contacts/tag-resource.html) in *AWS CLI Command Reference*.

## untag-resource

<a name="ssm-contacts_UntagResource_cli_topic"></a>

The following code example shows how to use untag-resource.

AWS CLI
To remove tags from a contact
The following untag-resource example removes the group1 tag from the specified contact.

```
aws ssm-contacts untag-resource \
    --resource-arn {{"arn:aws:ssm-contacts:us-west-2:123456789012:contact/akuam"}} \
    --tag-keys {{"group1"}}
```
This command produces no output.
For more information, see [Tagging](https://docs.aws.amazon.com/incident-manager/latest/userguide/tagging.html) in the *Incident Manager User Guide*.
+  For API details, see [UntagResource](https://awscli.amazonaws.com/v2/documentation/api/latest/reference/ssm-contacts/untag-resource.html) in *AWS CLI Command Reference*.

## update-contact-channel

<a name="ssm-contacts_UpdateContactChannel_cli_topic"></a>

The following code example shows how to use update-contact-channel.

AWS CLI
To update a contact channel
The following update-contact-channel example updates the name and delivery address of a contact channel.

```
aws ssm-contacts update-contact-channel \
    --contact-channel-id {{"arn:aws:ssm-contacts:us-west-2:123456789012:contact-channel/akuam/a1b2c3d4-5678-90ab-cdef-EXAMPLE11111"}} \
    --name {{"akuas voice channel"}} \
    --delivery-address '{{{"SimpleAddress": "+15005550198"}}}'
```
This command produces no output.
For more information, see [Contacts](https://docs.aws.amazon.com/incident-manager/latest/userguide/contacts.html) in the *Incident Manager User Guide*.
+  For API details, see [UpdateContactChannel](https://awscli.amazonaws.com/v2/documentation/api/latest/reference/ssm-contacts/update-contact-channel.html) in *AWS CLI Command Reference*.

## update-contact

<a name="ssm-contacts_UpdateContact_cli_topic"></a>

The following code example shows how to use update-contact.

AWS CLI
To update the engagement plan of contact
The following update-contact example updates the engagement plan of the contact Akua to include the three types of contacts channels. This is done after creating contact channels for Akua.

```
aws ssm-contacts update-contact \
    --contact-id {{"arn:aws:ssm-contacts:us-west-2:123456789012:contact/akuam"}} \
    --plan '{{{"Stages": [{"DurationInMinutes": 5, "Targets": [{"ChannelTargetInfo": {"ContactChannelId": "arn:aws:ssm-contacts:us-west-2:123456789012:contact-channel/akuam/a1b2c3d4-5678-90ab-cdef-EXAMPLE11111","RetryIntervalInMinutes": 1 }}]}, {"DurationInMinutes": 5, "Targets": [{"ChannelTargetInfo":{"ContactChannelId": "arn:aws:ssm-contacts:us-west-2:123456789012:contact-channel/akuam/a1b2c3d4-5678-90ab-cdef-EXAMPLE22222", "RetryIntervalInMinutes": 1}}]}, {"DurationInMinutes": 5, "Targets": [{"ChannelTargetInfo": {"ContactChannelId": "arn:aws:ssm-contacts:us-west-2:123456789012:contact-channel/akuam/a1b2c3d4-5678-90ab-cdef-EXAMPLE33333","RetryIntervalInMinutes": 1 }}]}]}}}'
```
This command produces no output.
For more information, see [Contacts](https://docs.aws.amazon.com/incident-manager/latest/userguide/contacts.html) in the *Incident Manager User Guide*.
+  For API details, see [UpdateContact](https://awscli.amazonaws.com/v2/documentation/api/latest/reference/ssm-contacts/update-contact.html) in *AWS CLI Command Reference*.
