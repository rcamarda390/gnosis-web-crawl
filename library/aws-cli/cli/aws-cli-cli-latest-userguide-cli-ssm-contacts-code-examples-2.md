---
title: "Incident Manager Contacts examples using AWS CLI: create-contact"
category: cli
audience: agent
tags: ["aws-cli"]
source_url: https://docs.aws.amazon.com/cli/latest/userguide/cli_ssm-contacts_code_examples.md
last_reviewed: 2026-11-25
verified_against: "AWS CLI v2 user guide snapshot 2026-11-25"
task: "Use Incident Manager Contacts examples using AWS CLI: create-contact."
relates_to:
  - by-subject/aws-cli/cli/aws-cli-cli-latest-userguide-cli-ssm-contacts-code-examples.md
  - by-subject/aws-cli/cli/aws-cli-cli-latest-userguide-cli-ssm-contacts-code-examples-3.md
---

# Incident Manager Contacts examples using AWS CLI

> Source: https://docs.aws.amazon.com/cli/latest/userguide/cli_ssm-contacts_code_examples.md · Verified against: AWS CLI v2 user guide snapshot 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use Incident Manager Contacts examples using AWS CLI: create-contact.

## create-contact

<a name="ssm-contacts_CreateContact_cli_topic"></a>

The following code example shows how to use create-contact.

AWS CLI
To create a contact
The following create-contact example creates a contact in your environment with a blank plan. The plan can be updated after creating contact channels. Use the create-contact-channel command with the output ARN of this command. After you have created contact channels for this contact use update-contact to update the plan.

```
aws ssm-contacts create-contact \
    --alias {{"akuam"}} \
    --display-name {{"Akua Mansa"}} \
    --type {{PERSONAL}} \
    --plan '{{{"Stages": []}}}'
```
Output:

```
{
    "ContactArn": "arn:aws:ssm-contacts:us-west-2:123456789012:contact/akuam"
}
```
For more information, see [Contacts](https://docs.aws.amazon.com/incident-manager/latest/userguide/contacts.html) in the *Incident Manager User Guide*.
+  For API details, see [CreateContact](https://awscli.amazonaws.com/v2/documentation/api/latest/reference/ssm-contacts/create-contact.html) in *AWS CLI Command Reference*.

## deactivate-contact-channel

<a name="ssm-contacts_DeactivateContactChannel_cli_topic"></a>

The following code example shows how to use deactivate-contact-channel.

AWS CLI
To deactivate a contact channel
The following deactivate-contact-channel example deactivates a contact channel. Deactivating a contact channel means the contact channel will no longer be paged during an incident. You can also reactivate a contact channel at any time using the activate-contact-channel command.

```
aws ssm-contacts deactivate-contact-channel \
    --contact-channel-id {{"arn:aws:ssm-contacts:us-west-2:123456789012:contact-channel/akuam/a1b2c3d4-5678-90ab-cdef-EXAMPLE11111"}}
```
This command produces no output.
For more information, see [Contacts](https://docs.aws.amazon.com/incident-manager/latest/userguide/contacts.html) in the *Incident Manager User Guide*.
+  For API details, see [DeactivateContactChannel](https://awscli.amazonaws.com/v2/documentation/api/latest/reference/ssm-contacts/deactivate-contact-channel.html) in *AWS CLI Command Reference*.

## delete-contact-channel

<a name="ssm-contacts_DeleteContactChannel_cli_topic"></a>

The following code example shows how to use delete-contact-channel.

AWS CLI
To delete a contact channel
The following delete-contact-channel example deletes a contact channel. Deleting a contact channel ensures the contact channel will not be paged during an incident.

```
aws ssm-contacts delete-contact-channel \
    --contact-channel-id {{"arn:aws:ssm-contacts:us-west-2:123456789012:contact-channel/akuam/a1b2c3d4-5678-90ab-cdef-EXAMPLE11111"}}
```
This command produces no output.
For more information, see [Contacts](https://docs.aws.amazon.com/incident-manager/latest/userguide/contacts.html) in the *Incident Manager User Guide*.
+  For API details, see [DeleteContactChannel](https://awscli.amazonaws.com/v2/documentation/api/latest/reference/ssm-contacts/delete-contact-channel.html) in *AWS CLI Command Reference*.

## delete-contact

<a name="ssm-contacts_DeleteContact_cli_topic"></a>

The following code example shows how to use delete-contact.

AWS CLI
To delete a contact
The following delete-contact example deletes a contact. The contact will no longer be reachable from any escalation plan that refers to them.

```
aws ssm-contacts delete-contact \
    --contact-id {{"arn:aws:ssm-contacts:us-west-2:123456789012:contact/alejr"}}
```
This command produces no output.
For more information, see [Contacts](https://docs.aws.amazon.com/incident-manager/latest/userguide/contacts.html) in the *Incident Manager User Guide*.
+  For API details, see [DeleteContact](https://awscli.amazonaws.com/v2/documentation/api/latest/reference/ssm-contacts/delete-contact.html) in *AWS CLI Command Reference*.
