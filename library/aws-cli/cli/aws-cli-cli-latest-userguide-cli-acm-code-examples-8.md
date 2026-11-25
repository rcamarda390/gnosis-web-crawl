---
title: "ACM examples using AWS CLI: update-certificate-options"
category: cli
audience: agent
tags: ["aws-cli"]
source_url: https://docs.aws.amazon.com/cli/latest/userguide/cli_acm_code_examples.md
last_reviewed: 2026-11-25
verified_against: "AWS CLI v2 user guide snapshot 2026-11-25"
task: "Use ACM examples using AWS CLI: update-certificate-options."
relates_to:
  - by-subject/aws-cli/cli/aws-cli-cli-latest-userguide-cli-acm-code-examples.md
  - by-subject/aws-cli/cli/aws-cli-cli-latest-userguide-cli-acm-code-examples-7.md
---

# ACM examples using AWS CLI

> Source: https://docs.aws.amazon.com/cli/latest/userguide/cli_acm_code_examples.md · Verified against: AWS CLI v2 user guide snapshot 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use ACM examples using AWS CLI: update-certificate-options.

## update-certificate-options

<a name="acm_UpdateCertificateOptions_cli_topic"></a>

The following code example shows how to use update-certificate-options.

AWS CLI
To update the certificate options
The following update-certificate-options example opts out of certificate transparency logging.

```
aws acm update-certificate-options \
    --certificate-arn {{arn:aws:acm:region:account:certificate/a1b2c3d4-5678-90ab-cdef-EXAMPLE11111}} \
    --options {{CertificateTransparencyLoggingPreference=DISABLED}}
```
This command produces no output.
For more information, see [Certificate Transparency Logging](https://docs.aws.amazon.com/acm/latest/userguide/acm-concepts.html#concept-transparency) in the *AWS Certificate Manager User Guide*.
+  For API details, see [UpdateCertificateOptions](https://awscli.amazonaws.com/v2/documentation/api/latest/reference/acm/update-certificate-options.html) in *AWS CLI Command Reference*.
