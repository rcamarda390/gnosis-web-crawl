---
title: "Data protection in the AWS CLI: Data encryption"
category: cli
audience: agent
tags: ["aws-cli"]
source_url: https://docs.aws.amazon.com/cli/latest/userguide/data-protection.md
last_reviewed: 2026-11-25
verified_against: "AWS CLI v2 user guide snapshot 2026-11-25"
task: "Use Data protection in the AWS CLI: Data encryption."
relates_to:
  - by-subject/aws-cli/cli/aws-cli-cli-latest-userguide-data-protection.md
---

# Data protection in the AWS CLI

> Source: https://docs.aws.amazon.com/cli/latest/userguide/data-protection.md · Verified against: AWS CLI v2 user guide snapshot 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use Data protection in the AWS CLI: Data encryption.

## Data encryption

<a name="security-data-encryption"></a>

A key feature of any secure service is that information is encrypted when it is not being actively used.

### Encryption at rest
<a name="security-data-encryption-at-rest"></a>

By default, the AWS CLI does not itself store any customer data other than the credentials it needs to interact with the AWS services on the user's behalf.

When the user enables the optional [cli_history](by-subject/aws-cli/cli/aws-cli-cli-latest-userguide-cli-configure-files.md) feature, the AWS CLI stores complete command execution history, including command parameters and API request/response data in ~/.aws/cli/history/history.db. You can disable this feature at any time by setting cli_history = disabled in the AWS CLI configuration. To store history in a different location, set the AWS_CLI_HISTORY_FILE environment variable.

If you use the AWS CLI to invoke an AWS service that transmits customer data to your local computer for storage, then refer to the Security & Compliance chapter in that service's User Guide for information on how that data is stored, protected, and encrypted.

### Encryption in transit
<a name="security-data-encryption-in-transit"></a>

By default, all data transmitted from the client computer running the AWS CLI and AWS service endpoints is encrypted by sending everything through a HTTPS/TLS connection.

You don't need to do anything to enable the use of HTTPS/TLS. It is always enabled unless you explicitly disable it for an individual command by using the --no-verify-ssl command line option.
