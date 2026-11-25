---
title: "Incident Manager Contacts examples using AWS CLI: get-contact-policy"
category: cli
audience: agent
tags: ["aws-cli"]
source_url: https://docs.aws.amazon.com/cli/latest/userguide/cli_ssm-contacts_code_examples.md
last_reviewed: 2026-11-25
verified_against: "AWS CLI v2 user guide snapshot 2026-11-25"
task: "Use Incident Manager Contacts examples using AWS CLI: get-contact-policy."
relates_to:
  - by-subject/aws-cli/cli/aws-cli-cli-latest-userguide-cli-ssm-contacts-code-examples.md
  - by-subject/aws-cli/cli/aws-cli-cli-latest-userguide-cli-ssm-contacts-code-examples-3.md
  - by-subject/aws-cli/cli/aws-cli-cli-latest-userguide-cli-ssm-contacts-code-examples-5.md
---

# Incident Manager Contacts examples using AWS CLI

> Source: https://docs.aws.amazon.com/cli/latest/userguide/cli_ssm-contacts_code_examples.md · Verified against: AWS CLI v2 user guide snapshot 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use Incident Manager Contacts examples using AWS CLI: get-contact-policy.

## get-contact-policy

<a name="ssm-contacts_GetContactPolicy_cli_topic"></a>

The following code example shows how to use get-contact-policy.

AWS CLI
To list the resource policies of a contact
The following get-contact-policy example lists the resource policies associated with the specified contact.

```
aws ssm-contacts get-contact-policy \
    --contact-arn {{"arn:aws:ssm-contacts:us-west-2:123456789012:contact/akuam"}}
```
Output:

```
{
    "ContactArn": "arn:aws:ssm-contacts:us-west-2:123456789012:contact/akuam",
    "Policy": "{\"Version\":\"2012-10-17\",\"Statement\":[{\"Sid\":\"SharePolicyForDocumentationDralia\",\"Effect\":\"Allow\",\"Principal\":{\"AWS\":\"123456789111\"},\"Action\":[\"ssm-contacts:GetContact\",\"ssm-contacts:StartEngagement\",\"ssm-contacts:DescribeEngagement\",\"ssm-contacts:ListPagesByEngagement\",\"ssm-contacts:StopEngagement\"],\"Resource\":[\"arn:aws:ssm-contacts:*:123456789012:contact/akuam\",\"arn:aws:ssm-contacts:*:123456789012:engagement/akuam/*\"]}]}"
}
```
For more information, see [Working with shared contacts and response plans](https://docs.aws.amazon.com/incident-manager/latest/userguide/sharing.html) in the *Incident Manager User Guide*.
+  For API details, see [GetContactPolicy](https://awscli.amazonaws.com/v2/documentation/api/latest/reference/ssm-contacts/get-contact-policy.html) in *AWS CLI Command Reference*.

## get-contact

<a name="ssm-contacts_GetContact_cli_topic"></a>

The following code example shows how to use get-contact.

AWS CLI
Example 1: To describe a contact plan
The following get-contact example describes a contact.

```
aws ssm-contacts get-contact \
    --contact-id {{"arn:aws:ssm-contacts:us-west-2:123456789012:contact/akuam"}}
```
Output:

```
{
    "ContactArn": "arn:aws:ssm-contacts:us-west-2:123456789012:contact/akuam",
    "Alias": "akuam",
    "DisplayName": "Akua Mansa",
    "Type": "PERSONAL",
    "Plan": {
        "Stages": [
            {
                "DurationInMinutes": 5,
                "Targets": [
                    {
                        "ChannelTargetInfo": {
                            "ContactChannelId": "arn:aws:ssm-contacts:us-west-2:123456789012:contact-channel/akuam/a1b2c3d4-5678-90ab-cdef-EXAMPLE11111",
                            "RetryIntervalInMinutes": 1
                        }
                    }
                ]
            },
            {
                "DurationInMinutes": 5,
                "Targets": [
                    {
                        "ChannelTargetInfo": {
                            "ContactChannelId": "arn:aws:ssm-contacts:us-west-2:123456789012:contact-channel/akuam/a1b2c3d4-5678-90ab-cdef-EXAMPLE22222",
                            "RetryIntervalInMinutes": 1
                        }
                    }
                ]
            },
            {
                "DurationInMinutes": 5,
                "Targets": [
                    {
                        "ChannelTargetInfo": {
                            "ContactChannelId": "arn:aws:ssm-contacts:us-west-2:123456789012:contact-channel/akuam/a1b2c3d4-5678-90ab-cdef-EXAMPLE33333",
                            "RetryIntervalInMinutes": 1
                        }
                    }
                ]
            }
        ]
    }
}
```
Example 2: To describe an escalation plan
The following get-contact example describes an escalation plan.
