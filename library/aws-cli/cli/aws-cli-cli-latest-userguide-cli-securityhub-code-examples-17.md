---
title: "Security Hub CSPM examples using AWS CLI: disable-security-hub"
category: cli
audience: agent
tags: ["aws-cli"]
source_url: https://docs.aws.amazon.com/cli/latest/userguide/cli_securityhub_code_examples.md
last_reviewed: 2026-11-25
verified_against: "AWS CLI v2 user guide snapshot 2026-11-25"
task: "Use Security Hub CSPM examples using AWS CLI: disable-security-hub."
relates_to:
  - by-subject/aws-cli/cli/aws-cli-cli-latest-userguide-cli-securityhub-code-examples.md
  - by-subject/aws-cli/cli/aws-cli-cli-latest-userguide-cli-securityhub-code-examples-16.md
  - by-subject/aws-cli/cli/aws-cli-cli-latest-userguide-cli-securityhub-code-examples-18.md
---

# Security Hub CSPM examples using AWS CLI

> Source: https://docs.aws.amazon.com/cli/latest/userguide/cli_securityhub_code_examples.md · Verified against: AWS CLI v2 user guide snapshot 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use Security Hub CSPM examples using AWS CLI: disable-security-hub.

## disable-security-hub

<a name="securityhub_DisableSecurityHub_cli_topic"></a>

The following code example shows how to use disable-security-hub.

AWS CLI
To disable AWS Security Hub
The following disable-security-hub example disables AWS Security Hub for the requesting account.

```
aws securityhub disable-security-hub
```
This command produces no output.
For more information, see [Disabling AWS Security Hub](https://docs.aws.amazon.com/securityhub/latest/userguide/securityhub-disable.html) in the *AWS Security Hub User Guide*.
+  For API details, see [DisableSecurityHub](https://awscli.amazonaws.com/v2/documentation/api/latest/reference/securityhub/disable-security-hub.html) in *AWS CLI Command Reference*.

## disassociate-from-administrator-account

<a name="securityhub_DisassociateFromAdministratorAccount_cli_topic"></a>

The following code example shows how to use disassociate-from-administrator-account.

AWS CLI
To disassociate from an administrator account
The following disassociate-from-administrator-account example disassociates the requesting account from its current administrator account.

```
aws securityhub disassociate-from-administrator-account
```
This command produces no output.
For more information, see [Managing administrator and member accounts](https://docs.aws.amazon.com/securityhub/latest/userguide/securityhub-accounts.html) in the *AWS Security Hub User Guide*.
+  For API details, see [DisassociateFromAdministratorAccount](https://awscli.amazonaws.com/v2/documentation/api/latest/reference/securityhub/disassociate-from-administrator-account.html) in *AWS CLI Command Reference*.

## disassociate-from-master-account

<a name="securityhub_DisassociateFromMasterAccount_cli_topic"></a>

The following code example shows how to use disassociate-from-master-account.

AWS CLI
To disassociate from an administrator account
The following disassociate-from-master-account example disassociates the requesting account from its current administrator account.

```
aws securityhub disassociate-from-master-account
```
This command produces no output.
For more information, see [Managing administrator and member accounts](https://docs.aws.amazon.com/securityhub/latest/userguide/securityhub-accounts.html) in the *AWS Security Hub User Guide*.
+  For API details, see [DisassociateFromMasterAccount](https://awscli.amazonaws.com/v2/documentation/api/latest/reference/securityhub/disassociate-from-master-account.html) in *AWS CLI Command Reference*.

## disassociate-members

<a name="securityhub_DisassociateMembers_cli_topic"></a>

The following code example shows how to use disassociate-members.

AWS CLI
To disassociate member accounts
The following disassociate-members example disassociates the specified member accounts from the requesting administrator account.

```
aws securityhub disassociate-members  \
    --account-ids {{"123456789111"}} {{"123456789222"}}
```
This command produces no output.
For more information, see [Managing administrator and member accounts](https://docs.aws.amazon.com/securityhub/latest/userguide/securityhub-accounts.html) in the *AWS Security Hub User Guide*.
+  For API details, see [DisassociateMembers](https://awscli.amazonaws.com/v2/documentation/api/latest/reference/securityhub/disassociate-members.html) in *AWS CLI Command Reference*.
