---
title: "Directory Service examples using AWS CLI: disable-directory-data-access"
category: cli
audience: agent
tags: ["aws-cli"]
source_url: https://docs.aws.amazon.com/cli/latest/userguide/cli_directory-service_code_examples.md
last_reviewed: 2026-11-25
verified_against: "AWS CLI v2 user guide snapshot 2026-11-25"
task: "Use Directory Service examples using AWS CLI: disable-directory-data-access."
relates_to:
  - by-subject/aws-cli/cli/aws-cli-cli-latest-userguide-cli-directory-service-code-examples.md
---

# Directory Service examples using AWS CLI

> Source: https://docs.aws.amazon.com/cli/latest/userguide/cli_directory-service_code_examples.md · Verified against: AWS CLI v2 user guide snapshot 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use Directory Service examples using AWS CLI: disable-directory-data-access.

## disable-directory-data-access

<a name="directory-service_DisableDirectoryDataAccess_cli_topic"></a>

The following code example shows how to use disable-directory-data-access.

AWS CLI
To disable Directory Service Data API for a directory
The following disable-directory-data-access example disables the Directory Service Data API for the specified directory.

```
aws ds disable-directory-data-access \
    --directory-id {{d-1234567890}}
```
This command produces no output.
For more information, see [Enabling or disabling user and group management or AWS Directory Service Data](https://docs.aws.amazon.com/directoryservice/latest/admin-guide/ms_ad_users_groups_mgmt_enable_disable.html) in the *AWS Directory Service Administration Guide*.
+  For API details, see [DisableDirectoryDataAccess](https://awscli.amazonaws.com/v2/documentation/api/latest/reference/ds/disable-directory-data-access.html) in *AWS CLI Command Reference*.

## enable-directory-data-access

<a name="directory-service_EnableDirectoryDataAccess_cli_topic"></a>

The following code example shows how to use enable-directory-data-access.

AWS CLI
To enable Directory Service Data API for a directory
The following enable-directory-data-access example enables the Directory Service Data API for the specified directory.

```
aws ds enable-directory-data-access \
    --directory-id {{d-1234567890}}
```
This command produces no output.
For more information, see [Enabling or disabling user and group management or AWS Directory Service Data](https://docs.aws.amazon.com/directoryservice/latest/admin-guide/ms_ad_users_groups_mgmt_enable_disable.html) in the *AWS Directory Service Administration Guide*.
+  For API details, see [EnableDirectoryDataAccess](https://awscli.amazonaws.com/v2/documentation/api/latest/reference/ds/enable-directory-data-access.html) in *AWS CLI Command Reference*.

## reset-user-password

<a name="directory-service_ResetUserPassword_cli_topic"></a>

The following code example shows how to use reset-user-password.

AWS CLI
To reset a user password in a directory
The following reset-user-password example resets and enables the specified user in the specified directory.

```
aws ds reset-user-password \
    --directory-id {{d-1234567890}} \
    --user-name '{{john.doe}}' \
    --new-{{password}} 'password'
```
This command produces no output.
For more information, see [Resetting and enabling an AWS Managed Microsoft AD user's password](https://docs.aws.amazon.com/directoryservice/latest/admin-guide/ms_ad_reset_user_pswd.html) in the *AWS Directory Service Administration Guide*.
+  For API details, see [ResetUserPassword](https://awscli.amazonaws.com/v2/documentation/api/latest/reference/ds/reset-user-password.html) in *AWS CLI Command Reference*.
