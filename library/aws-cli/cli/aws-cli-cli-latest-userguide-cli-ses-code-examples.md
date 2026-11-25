---
title: "Amazon SES examples using AWS CLI"
category: cli
audience: agent
tags: ["aws-cli"]
source_url: https://docs.aws.amazon.com/cli/latest/userguide/cli_ses_code_examples.md
last_reviewed: 2026-11-25
verified_against: "AWS CLI v2 user guide snapshot 2026-11-25"
task: "Use Amazon SES examples using AWS CLI."
relates_to:
  - by-subject/aws-cli/cli/aws-cli-cli-latest-userguide-cli-ses-code-examples-2.md
---

# Amazon SES examples using AWS CLI

> Source: https://docs.aws.amazon.com/cli/latest/userguide/cli_ses_code_examples.md · Verified against: AWS CLI v2 user guide snapshot 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use Amazon SES examples using AWS CLI.

The following code examples show you how to perform actions and implement common scenarios by using the AWS Command Line Interface with Amazon SES.

*Actions* are code excerpts from larger programs and must be run in context. While actions show you how to call individual service functions, you can see actions in context in their related scenarios.

Each example includes a link to the complete source code, where you can find instructions on how to set up and run the code in context.

Topics
+ Actions

## Actions

<a name="actions"></a>

## delete-identity

<a name="ses_DeleteIdentity_cli_topic"></a>

The following code example shows how to use delete-identity.

AWS CLI
To delete an identity
The following delete-identity example deletes an identity from the list of identities verified with Amazon SES.

```
aws ses delete-identity \
    --identity {{user@example.com}}
```
This command produces no output.
For more information, see [Verified identities in Amazon SES](https://docs.aws.amazon.com/ses/latest/dg/verify-addresses-and-domains.html) in the *Amazon Simple Email Service Developer Guide*.
+  For API details, see [DeleteIdentity](https://awscli.amazonaws.com/v2/documentation/api/latest/reference/ses/delete-identity.html) in *AWS CLI Command Reference*.

## get-identity-dkim-attributes

<a name="ses_GetIdentityDkimAttributes_cli_topic"></a>

The following code example shows how to use get-identity-dkim-attributes.

AWS CLI
To get the Amazon SES Easy DKIM attributes for a list of identities
The following get-identity-dkim-attributes example retrieves the Amazon SES Easy DKIM attributes for a list of identities.

```
aws ses get-identity-dkim-attributes \
    --identities {{"example.com"}} {{"user@example.com"}}
```
Output:

```
{
    "DkimAttributes": {
        "example.com": {
            "DkimTokens": [
                "EXAMPLEjcs5xoyqytjsotsijas7236gr",
                "EXAMPLEjr76cvoc6mysspnioorxsn6ep",
                "EXAMPLEkbmkqkhlm2lyz77ppkulerm4k"
            ],
            "DkimEnabled": true,
            "DkimVerificationStatus": "Success"
        },
        "user@example.com": {
            "DkimEnabled": false,
            "DkimVerificationStatus": "NotStarted"
        }
    }
}
```
If you call this command with an identity that you have never submitted for verification, that identity won't appear in the output.
For more information, see [Easy DKIM in Amazon SES](https://docs.aws.amazon.com/ses/latest/dg/send-email-authentication-dkim-easy.html) in the *Amazon Simple Email Service Developer Guide*.
+  For API details, see [GetIdentityDkimAttributes](https://awscli.amazonaws.com/v2/documentation/api/latest/reference/ses/get-identity-dkim-attributes.html) in *AWS CLI Command Reference*.
