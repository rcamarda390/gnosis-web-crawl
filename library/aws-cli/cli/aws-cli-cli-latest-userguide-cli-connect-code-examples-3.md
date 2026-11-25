---
title: "Connect Customer examples using AWS CLI: get-contact-attributes"
category: cli
audience: agent
tags: ["aws-cli"]
source_url: https://docs.aws.amazon.com/cli/latest/userguide/cli_connect_code_examples.md
last_reviewed: 2026-11-25
verified_against: "AWS CLI v2 user guide snapshot 2026-11-25"
task: "Use Connect Customer examples using AWS CLI: get-contact-attributes."
relates_to:
  - by-subject/aws-cli/cli/aws-cli-cli-latest-userguide-cli-connect-code-examples.md
  - by-subject/aws-cli/cli/aws-cli-cli-latest-userguide-cli-connect-code-examples-2.md
  - by-subject/aws-cli/cli/aws-cli-cli-latest-userguide-cli-connect-code-examples-4.md
---

# Connect Customer examples using AWS CLI

> Source: https://docs.aws.amazon.com/cli/latest/userguide/cli_connect_code_examples.md · Verified against: AWS CLI v2 user guide snapshot 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use Connect Customer examples using AWS CLI: get-contact-attributes.

## get-contact-attributes

<a name="connect_GetContactAttributes_cli_topic"></a>

The following code example shows how to use get-contact-attributes.

AWS CLI
To retrieve the attributes for a contact
The following get-contact-attributes example retrieves the attributes that were set for the specified Amazon Connect contact.

```
aws connect get-contact-attributes \
    --instance-id {{a1b2c3d4-5678-90ab-cdef-EXAMPLE11111}} \
    --initial-contact-id {{a1b2c3d4-5678-90ab-cdef-EXAMPLE22222}}
```
Output:

```
{
    "Attributes": {
        "greetingPlayed": "true"
    }
}
```
For more information, see [Use Amazon Connect Contact Attributes](https://docs.aws.amazon.com/connect/latest/adminguide/connect-contact-attributes.html) in the *Amazon Connect Administrator Guide*.
+  For API details, see [GetContactAttributes](https://awscli.amazonaws.com/v2/documentation/api/latest/reference/connect/get-contact-attributes.html) in *AWS CLI Command Reference*.

## list-contact-flows

<a name="connect_ListContactFlows_cli_topic"></a>

The following code example shows how to use list-contact-flows.

AWS CLI
To list the contact flows in an instance
The following list-contact-flows example lists the contact flows in the specified Amazon Connect instance.

```
aws connect list-contact-flows \
    --instance-id {{a1b2c3d4-5678-90ab-cdef-EXAMPLE11111}}
```
Output:

```
{
    "ContactFlowSummaryList": [
        {
            "Id": "a1b2c3d4-5678-90ab-cdef-EXAMPLE22222",
            "Arn": "arn:aws:connect:us-west-2:123456789012:instance/a1b2c3d4-5678-90ab-cdef-EXAMPLE11111/contact-flow/a1b2c3d4-5678-90ab-cdef-EXAMPLE22222",
            "Name": "Default queue transfer",
            "ContactFlowType": "QUEUE_TRANSFER"
        },
        {
            "Id": "a1b2c3d4-5678-90ab-cdef-EXAMPLE33333",
            "Arn": "arn:aws:connect:us-west-2:123456789012:instance/a1b2c3d4-5678-90ab-cdef-EXAMPLE11111/contact-flow/a1b2c3d4-5678-90ab-cdef-EXAMPLE33333",
            "Name": "Default agent hold",
            "ContactFlowType": "AGENT_HOLD"
        },
        {
            "Id": "a1b2c3d4-5678-90ab-cdef-EXAMPLE44444",
            "Arn": "arn:aws:connect:us-west-2:123456789012:instance/a1b2c3d4-5678-90ab-cdef-EXAMPLE11111/contact-flow/a1b2c3d4-5678-90ab-cdef-EXAMPLE44444",
            "Name": "Default customer hold",
            "ContactFlowType": "CUSTOMER_HOLD"
        }
    ]
}
```
For more information, see [Create Amazon Connect Contact Flows](https://docs.aws.amazon.com/connect/latest/adminguide/connect-contact-flows.html) in the *Amazon Connect Administrator Guide*.
+  For API details, see [ListContactFlows](https://awscli.amazonaws.com/v2/documentation/api/latest/reference/connect/list-contact-flows.html) in *AWS CLI Command Reference*.

## list-hours-of-operations

<a name="connect_ListHoursOfOperations_cli_topic"></a>

The following code example shows how to use list-hours-of-operations.

AWS CLI
To list the hours of operation in an instance
The following list-hours-of-operations example lists the hours of operations for the specified Amazon Connect instance.

```
aws connect list-hours-of-operations \
    --instance-id {{a1b2c3d4-5678-90ab-cdef-EXAMPLE11111}}
```
Output:

```
{
    "HoursOfOperationSummaryList": [
        {
            "Id": "a1b2c3d4-5678-90ab-cdef-EXAMPLE22222",
            "Arn": "arn:aws:connect:us-west-2:123456789012:instance/a1b2c3d4-5678-90ab-cdef-EXAMPLE11111/operating-hours/a1b2c3d4-5678-90ab-cdef-EXAMPLE22222",
            "Name": "Basic Hours"
        }
    ]
}
```
For more information, see [Set the Hours of Operation for a Queue](https://docs.aws.amazon.com/connect/latest/adminguide/set-hours-operation.html) in the *Amazon Connect Administrator Guide*.
+  For API details, see [ListHoursOfOperations](https://awscli.amazonaws.com/v2/documentation/api/latest/reference/connect/list-hours-of-operations.html) in *AWS CLI Command Reference*.
