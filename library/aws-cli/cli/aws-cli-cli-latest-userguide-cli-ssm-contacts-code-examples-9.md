---
title: "Incident Manager Contacts examples using AWS CLI: send-activation-code"
category: cli
audience: agent
tags: ["aws-cli"]
source_url: https://docs.aws.amazon.com/cli/latest/userguide/cli_ssm-contacts_code_examples.md
last_reviewed: 2026-11-25
verified_against: "AWS CLI v2 user guide snapshot 2026-11-25"
task: "Use Incident Manager Contacts examples using AWS CLI: send-activation-code."
relates_to:
  - by-subject/aws-cli/cli/aws-cli-cli-latest-userguide-cli-ssm-contacts-code-examples.md
  - by-subject/aws-cli/cli/aws-cli-cli-latest-userguide-cli-ssm-contacts-code-examples-8.md
  - by-subject/aws-cli/cli/aws-cli-cli-latest-userguide-cli-ssm-contacts-code-examples-10.md
---

# Incident Manager Contacts examples using AWS CLI

> Source: https://docs.aws.amazon.com/cli/latest/userguide/cli_ssm-contacts_code_examples.md · Verified against: AWS CLI v2 user guide snapshot 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use Incident Manager Contacts examples using AWS CLI: send-activation-code.

## send-activation-code

<a name="ssm-contacts_SendActivationCode_cli_topic"></a>

The following code example shows how to use send-activation-code.

AWS CLI
To send an activation code
The following send-activation-code example sends an activation code and message to the specified contact channel.

```
aws ssm-contacts send-activation-code \
    --contact-channel-id {{"arn:aws:ssm-contacts:us-west-2:123456789012:contact-channel/akuam/a1b2c3d4-5678-90ab-cdef-EXAMPLE11111"}}
```
This command produces no output.
For more information, see [Contacts](https://docs.aws.amazon.com/incident-manager/latest/userguide/contacts.html) in the *Incident Manager User Guide*.
+  For API details, see [SendActivationCode](https://awscli.amazonaws.com/v2/documentation/api/latest/reference/ssm-contacts/send-activation-code.html) in *AWS CLI Command Reference*.

## start-engagement

<a name="ssm-contacts_StartEngagement_cli_topic"></a>

The following code example shows how to use start-engagement.

AWS CLI
Example 1: To page a contact's contact channels
The following start-engagement example pages a contact's contact channels. Sender, subject, public-subject, and public-content are all free from fields. Incident Manager sends the subject and content to the provided VOICE or EMAIL contact channels. Incident Manager sends the public-subject and public-content to the provided SMS contact channels. Sender is used to track who started the engagement.

```
aws ssm-contacts start-engagement \
    --contact-id  {{"arn:aws:ssm-contacts:us-west-2:123456789012:contact/akuam"}} \
    --sender {{"cli"}} \
    --subject {{"cli-test"}} \
    --content {{"Testing engagements via CLI"}} \
    --public-subject {{"cli-test"}} \
    --public-content {{"Testing engagements va CLI"}}
```
Output:

```
{
    "EngagementArn": "arn:aws:ssm-contacts:us-west-2:123456789012:engagement/akuam/a1b2c3d4-5678-90ab-cdef-EXAMPLE11111"
}
```
For more information, see [Contacts](https://docs.aws.amazon.com/incident-manager/latest/userguide/contacts.html) in the *Incident Manager User Guide*.
Example 2: To page a contact in the provided escalation plan.
The following start-engagement example engages contacts through an escalation plan. Each contact is paged according to their engagement plan.

```
aws ssm-contacts start-engagement \
    --contact-id  {{"arn:aws:ssm-contacts:us-west-2:123456789012:contact/example_escalation"}} \
    --sender {{"cli"}} \
    --subject {{"cli-test"}} \
    --content {{"Testing engagements via CLI"}} \
    --public-subject {{"cli-test"}} \
    --public-content {{"Testing engagements va CLI"}}
```
Output:

## start-engagement (cont. 1)

```
{
    "EngagementArn": "arn:aws:ssm-contacts:us-west-2:123456789012:engagement/example_escalation/a1b2c3d4-5678-90ab-cdef-EXAMPLE22222"
}
```
For more information, see [Contacts](https://docs.aws.amazon.com/incident-manager/latest/userguide/contacts.html) in the *Incident Manager User Guide*.
+  For API details, see [StartEngagement](https://awscli.amazonaws.com/v2/documentation/api/latest/reference/ssm-contacts/start-engagement.html) in *AWS CLI Command Reference*.

## stop-engagement

<a name="ssm-contacts_StopEngagement_cli_topic"></a>

The following code example shows how to use stop-engagement.

AWS CLI
To stop an engagement
The following stop-engagement example stops an engagement from paging further contacts and contact channels.

```
aws ssm-contacts stop-engagement \
    --engagement-id {{"arn:aws:ssm-contacts:us-west-2:123456789012:engagement/example_escalation/a1b2c3d4-5678-90ab-cdef-EXAMPLE11111"}}
```
This command produces no output.
For more information, see [Contacts](https://docs.aws.amazon.com/incident-manager/latest/userguide/contacts.html) in the *Incident Manager User Guide*.
+  For API details, see [StopEngagement](https://awscli.amazonaws.com/v2/documentation/api/latest/reference/ssm-contacts/stop-engagement.html) in *AWS CLI Command Reference*.
