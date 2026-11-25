---
title: "Troubleshooting errors for the AWS CLI: Access denied errors"
category: cli
audience: agent
tags: ["aws-cli"]
source_url: https://docs.aws.amazon.com/cli/latest/userguide/cli-chap-troubleshooting.md
last_reviewed: 2026-11-25
verified_against: "AWS CLI v2 user guide snapshot 2026-11-25"
task: "Use Troubleshooting errors for the AWS CLI: Access denied errors."
relates_to:
  - by-subject/aws-cli/cli/aws-cli-cli-latest-userguide-cli-chap-troubleshooting.md
  - by-subject/aws-cli/cli/aws-cli-cli-latest-userguide-cli-chap-troubleshooting-7.md
  - by-subject/aws-cli/cli/aws-cli-cli-latest-userguide-cli-chap-troubleshooting-9.md
---

# Troubleshooting errors for the AWS CLI

> Source: https://docs.aws.amazon.com/cli/latest/userguide/cli-chap-troubleshooting.md · Verified against: AWS CLI v2 user guide snapshot 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use Troubleshooting errors for the AWS CLI: Access denied errors.

## Access denied errors

<a name="tshoot-access-denied"></a>

Possible cause: The AWS CLI program file doesn't have "run" permission
On Linux or macOS, make sure that the aws program has run permissions for the calling user. Typically, the permissions are set to 755.
To add run permission for your user, run the following command, substituting {{\~/.local/bin/aws}} with the path to the program on your computer.

```
$ chmod +x {{~/.local/bin/aws}}
```
Back to top

Possible cause: Your IAM identity doesn't have permission to perform the operation
*Example error text:*

```
$ aws s3 ls
An error occurred (AcessDenied) when calling the ListBuckets operation: Access denied.
```
When you run a AWS CLI command, AWS operations are performed on your behalf, using credentials that associate you with an IAM account or role. The policies attached must grant you permission to call the API actions that correspond to the commands that you run with the AWS CLI.
Most commands call a single action with a name that matches the command name. However, custom commands like aws s3 sync call multiple APIs. You can see which APIs a command calls by using the --debug option.
If you are sure that the user or role has the proper permissions assigned by policy, make sure that your AWS CLI command is using the credentials you expect. See the next section about credentials to verify that the credentials the AWS CLI is using are the ones that you expect.
For information about assigning IAM permissions, see [Overview of Access Management: Permissions and Policies](https://docs.aws.amazon.com/IAM/latest/UserGuide/introduction_access-management.html) in the *IAM User Guide*.
Back to top

## Invalid credentials and key errors

<a name="tshoot-permissions-wrongcreds"></a>

*Example error text:*

```
$ aws s3 ls
An error occurred (InvalidAccessKeyId) when calling the ListBuckets operation: The AWS Access Key Id
you provided does not exist in our records.
```

```
$ aws s3 ls
An error occurred (InvalidClientTokenId) when calling the ListBuckets operation: The security token
included in the request is invalid.
```

Possible cause: The AWS CLI is reading incorrect credentials or from an unexpected location
The AWS CLI might be reading credentials from a different location than you expect, or your key pair information is incorrect. You can run aws configure list to confirm which credentials are used.
The following example shows how to check the credentials used for the default profile.

```
$ aws configure list
NAME       : VALUE                : TYPE                    : LOCATION
profile    : <not set>            : None                    : None
access_key : ****************ABCD : shared-credentials-file :
secret_key : ****************ABCD : shared-credentials-file :
region     : us-west-2            : env                     : AWS_DEFAULT_REGION
```
The following example shows how to check the credentials of a named profile.
