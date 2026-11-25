---
title: "Troubleshooting errors for the AWS CLI: Invalid credentials and key errors (cont. 1)"
category: cli
audience: agent
tags: ["aws-cli"]
source_url: https://docs.aws.amazon.com/cli/latest/userguide/cli-chap-troubleshooting.md
last_reviewed: 2026-11-25
verified_against: "AWS CLI v2 user guide snapshot 2026-11-25"
task: "Use Troubleshooting errors for the AWS CLI: Invalid credentials and key errors (cont. 1)."
relates_to:
  - by-subject/aws-cli/cli/aws-cli-cli-latest-userguide-cli-chap-troubleshooting.md
  - by-subject/aws-cli/cli/aws-cli-cli-latest-userguide-cli-chap-troubleshooting-8.md
  - by-subject/aws-cli/cli/aws-cli-cli-latest-userguide-cli-chap-troubleshooting-10.md
---

# Troubleshooting errors for the AWS CLI

> Source: https://docs.aws.amazon.com/cli/latest/userguide/cli-chap-troubleshooting.md · Verified against: AWS CLI v2 user guide snapshot 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use Troubleshooting errors for the AWS CLI: Invalid credentials and key errors (cont. 1).

## Invalid credentials and key errors (cont. 1)

```
$ aws configure list --profile dev01
NAME       : VALUE                : TYPE                    : LOCATION
profile    : dev01                : None                    : --profile
access_key : ****************ABCD : shared-credentials-file :
secret_key : ****************ABCD : shared-credentials-file :
region     : us-west-2            : config-file             : ~/.aws/config
```
To confirm your key pair details, check your config and credentials files. For more information on config and credentials files, see [Configuration and credential file settings in the AWS CLI](by-subject/aws-cli/cli/aws-cli-cli-latest-userguide-cli-configure-files.md). For more information on credentials and authentication, including credentials precedence, see [Authentication and access credentials for the AWS CLI](by-subject/aws-cli/cli/aws-cli-cli-latest-userguide-cli-chap-authentication.md).
Back to top

Possible cause: Your computer's clock is out of sync
If you are using valid credentials, your clock might be out of sync. On Linux or macOS, run date to check the time.

```
$ date
```
If your system clock is not correct within a few minutes, use ntpd to sync it.

```
$ sudo service ntpd stop
$ sudo ntpdate time.nist.gov
$ sudo service ntpd start
$ ntpstat
```
On Windows, use the date and time options in the Control Panel to configure your system clock.
Back to top

## Signature does not match errors

<a name="tshoot-signature-does-not-match"></a>

*Example error text:*

```
$ aws s3 ls
An error occurred (SignatureDoesNotMatch) when calling the ListBuckets operation: The request signature we
calculated does not match the signature you provided. Check your key and signing method.
```

When the AWS CLI runs a command, it sends an encrypted request to the AWS servers to perform the appropriate AWS service operations. Your credentials (the access key and secret key) are involved in the encryption and enable AWS to authenticate the person making the request. There are several things that can interfere with the correct operation of this process, as follows.

Possible cause: Your clock is out of sync with the AWS servers
To help protect against [replay attacks](https://wikipedia.org/wiki/Replay_attack), the current time can be used during the encryption/decryption process. If the time of the client and server disagree by more than the allowed amount, the process can fail and the request is rejected. This can also happen when you run a command in a virtual machine whose clock is out of sync with the host machine's clock. One possible cause is when the virtual machine hibernates and takes some time after waking up to sync the clock with the host machine.
On Linux or macOS, run date to check the time.

```
$ date
```
If your system clock is not correct within a few minutes, use ntpd to sync it.

```
$ sudo service ntpd stop
$ sudo ntpdate time.nist.gov
$ sudo service ntpd start
$ ntpstat
```
On Windows, use the date and time options in the Control Panel to configure your system clock.
Back to top

## Signature does not match errors (cont. 1)

Possible cause: Your operating system is mishandling AWS keys that contain certain special characters
If your AWS keys include certain special characters, such as -, +, /, or %, some operating system variants process the string improperly and cause the key string to be interpreted incorrectly.
If you process your keys using other tools or scripts, such as tools that build the credentials file on a new instance as part of its creation, those tools and scripts might have their own handling of special characters that causes them to be transformed into something that AWS no longer recognizes.
We suggest regenerating the secret key to get one that does not include the special character causing issues.
Back to top
