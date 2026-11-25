---
title: "Amazon SES examples using AWS CLI: send-email"
category: cli
audience: agent
tags: ["aws-cli"]
source_url: https://docs.aws.amazon.com/cli/latest/userguide/cli_ses_code_examples.md
last_reviewed: 2026-11-25
verified_against: "AWS CLI v2 user guide snapshot 2026-11-25"
task: "Use Amazon SES examples using AWS CLI: send-email."
relates_to:
  - by-subject/aws-cli/cli/aws-cli-cli-latest-userguide-cli-ses-code-examples.md
  - by-subject/aws-cli/cli/aws-cli-cli-latest-userguide-cli-ses-code-examples-3.md
  - by-subject/aws-cli/cli/aws-cli-cli-latest-userguide-cli-ses-code-examples-5.md
---

# Amazon SES examples using AWS CLI

> Source: https://docs.aws.amazon.com/cli/latest/userguide/cli_ses_code_examples.md · Verified against: AWS CLI v2 user guide snapshot 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use Amazon SES examples using AWS CLI: send-email.

## send-email

<a name="ses_SendEmail_cli_topic"></a>

The following code example shows how to use send-email.

AWS CLI
To send a formatted email using Amazon SES
The following send-email example sends a formatted email.

```
aws ses send-email \
    --from {{sender@example.com}} \
    --destination {{file://destination.json}} \
    --message {{file://message.json}}
```
The destination and the message are JSON data structures saved in .json files in the current directory.
Contents of destination.json:

```
{
    "ToAddresses": [
        "recipient1@example.com",
        "recipient2@example.com"
    ],
    "CcAddresses": [
        "recipient3@example.com"
    ],
    "BccAddresses": []
}
```
Contents of message.json:

```
{
    "Subject": {
        "Data": "Test email sent using the AWS CLI",
        "Charset": "UTF-8"
    },
    "Body": {
        "Text": {
            "Data": "This is the message body in text format.",
            "Charset": "UTF-8"
        },
        "Html": {
            "Data": "This message body contains HTML formatting. It can, for example, contain links like this one: <a class=\"ulink\" href=\"http://docs.aws.amazon.com/ses/latest/DeveloperGuide\" target=\"_blank\">Amazon SES Developer Guide</a>.",
            "Charset": "UTF-8"
        }
    }
}
```
Output:

## send-email (cont. 1)

```
{
    "MessageId": "EXAMPLEf3a5efcd1-51adec81-d2a4-4e3f-9fe2-5d85c1b23783-000000"
}
```
Replace the sender and recipient email addresses with the ones you want to use. Note that the sender's email address must be verified with Amazon SES. Until you are granted production access to Amazon SES, you must also verify the email address of each recipient unless the recipient is the Amazon SES mailbox simulator. For more information on verification, see [Verified identities in Amazon SES](https://docs.aws.amazon.com/ses/latest/dg/verify-addresses-and-domains.html) in the *Amazon Simple Email Service Developer Guide*.
The Message ID in the output indicates that the call to send-email was successful.
If you don't receive the email, check your Junk box.
For more information, see [Sending formatted email using the Amazon SES API](https://docs.aws.amazon.com/ses/latest/dg/send-email-formatted.html) in the *Amazon Simple Email Service Developer Guide*.
+  For API details, see [SendEmail](https://awscli.amazonaws.com/v2/documentation/api/latest/reference/ses/send-email.html) in *AWS CLI Command Reference*.

## send-raw-email

<a name="ses_SendRawEmail_cli_topic"></a>

The following code example shows how to use send-raw-email.

AWS CLI
To send a raw email using Amazon SES
The following send-raw-email example sends an email with a TXT attachment.

```
aws ses send-raw-email \
    --cli-binary-format {{raw-in-base64-out}} \
    --raw-message {{file://message.json}}
```
The raw message is a JSON data structure saved in a file named message.json in the current directory.
Contents of message.json:

```
{
    "Data": "From: sender@example.com\nTo: recipient@example.com\nSubject: Test email sent using the AWS CLI (contains an attachment)\nMIME-Version: 1.0\nContent-type: Multipart/Mixed; boundary=\"NextPart\"\n\n--NextPart\nContent-Type: text/plain\n\nThis is the message body.\n\n--NextPart\nContent-Type: text/plain;\nContent-Disposition: attachment; filename=\"attachment.txt\"\n\nThis is the text in the attachment.\n\n--NextPart--"
}
```
As you can see, "Data" is one long string that contains the entire raw email content in MIME format, including an attachment called attachment.txt.
Output:
