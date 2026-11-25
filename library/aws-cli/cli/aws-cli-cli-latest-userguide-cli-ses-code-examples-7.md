---
title: "Amazon SES examples using AWS CLI: verify-email-identity"
category: cli
audience: agent
tags: ["aws-cli"]
source_url: https://docs.aws.amazon.com/cli/latest/userguide/cli_ses_code_examples.md
last_reviewed: 2026-11-25
verified_against: "AWS CLI v2 user guide snapshot 2026-11-25"
task: "Use Amazon SES examples using AWS CLI: verify-email-identity."
relates_to:
  - by-subject/aws-cli/cli/aws-cli-cli-latest-userguide-cli-ses-code-examples.md
  - by-subject/aws-cli/cli/aws-cli-cli-latest-userguide-cli-ses-code-examples-6.md
---

# Amazon SES examples using AWS CLI

> Source: https://docs.aws.amazon.com/cli/latest/userguide/cli_ses_code_examples.md · Verified against: AWS CLI v2 user guide snapshot 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use Amazon SES examples using AWS CLI: verify-email-identity.

## verify-email-identity

<a name="ses_VerifyEmailIdentity_cli_topic"></a>

The following code example shows how to use verify-email-identity.

AWS CLI
To verify an email address with Amazon SES
The following verify-email-identity example verifies an email address.

```
aws ses verify-email-identity \
    --email-address {{user@example.com}}
```
This command produces no output.
Before you can send an email using Amazon SES, you must verify the address or domain that you are sending the email from to prove that you own it. If you do not have production access yet, you also need to verify any email addresses that you send emails to except for email addresses provided by the Amazon SES mailbox simulator.
After verify-email-identity is called, the email address will receive a verification email. The user must click on the link in the email to complete the verification process.
For more information, see [Creating and verifying identities in Amazon SES](https://docs.aws.amazon.com/ses/latest/dg/creating-identities.html) in the *Amazon Simple Email Service Developer Guide*.
+  For API details, see [VerifyEmailIdentity](https://awscli.amazonaws.com/v2/documentation/api/latest/reference/ses/verify-email-identity.html) in *AWS CLI Command Reference*.
