---
title: "Troubleshooting errors for the AWS CLI: SSL certificate errors"
category: cli
audience: agent
tags: ["aws-cli"]
source_url: https://docs.aws.amazon.com/cli/latest/userguide/cli-chap-troubleshooting.md
last_reviewed: 2026-11-25
verified_against: "AWS CLI v2 user guide snapshot 2026-11-25"
task: "Use Troubleshooting errors for the AWS CLI: SSL certificate errors."
relates_to:
  - by-subject/aws-cli/cli/aws-cli-cli-latest-userguide-cli-chap-troubleshooting.md
  - by-subject/aws-cli/cli/aws-cli-cli-latest-userguide-cli-chap-troubleshooting-9.md
  - by-subject/aws-cli/cli/aws-cli-cli-latest-userguide-cli-chap-troubleshooting-11.md
---

# Troubleshooting errors for the AWS CLI

> Source: https://docs.aws.amazon.com/cli/latest/userguide/cli-chap-troubleshooting.md · Verified against: AWS CLI v2 user guide snapshot 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use Troubleshooting errors for the AWS CLI: SSL certificate errors.

## SSL certificate errors

<a name="tshoot-certificate-verify-failed"></a>

Possible cause: The AWS CLI doesn't trust your proxy's certificate
*Example error text:*

```
$ aws s3 ls
[SSL: CERTIFICATE_VERIFY_FAILED] certificate verify failed
```
When you use a AWS CLI command, you receive an [SSL: CERTIFICATE_VERIFY_FAILED] certificate verify failed error message. This is caused by the AWS CLI not trusting your proxy's certificate due to factors such as your proxy's certificate being self-signed, with your company set as the Certification Authority (CA). This prevents the AWS CLI from finding your companies CA root certificate in the local CA registry.
To fix this, instruct the AWS CLI where to find your companies .pem file using the ca\_bundle configuration file setting, [--ca-bundle](by-subject/aws-cli/cli/aws-cli-cli-latest-userguide-cli-configure-options.md) command line option, or the AWS\_CA\_BUNDLE environment variable.
Back to top

Possible cause: Your configuration isn't pointing to the correct CA root certificate location
*Example error text:*

```
$ aws s3 ls
SSL validation failed for {{regionname}} [Errno 2] No such file or directory
```
This is caused by your Certification Authority (CA) bundle file location being configured incorrectly in the AWS CLI. To fix this, confirm where your companies .pem file is located and update the AWS CLI configuration by using the ca\_bundle configuration file setting, [--ca-bundle](by-subject/aws-cli/cli/aws-cli-cli-latest-userguide-cli-configure-options.md) command line option, or the AWS\_CA\_BUNDLE environment variable.
Back to top

Possible cause: Your configuration isn't using the correct AWS Region
*Example error text:*

## SSL certificate errors (cont. 1)

```
$ aws s3 ls
[SSL: CERTIFICATE_ VERIFY_FAILED] certificate verify failed
```
Errors or unexpected results might occur if an AWS service isn't available for your specified AWS Region or your resources are located in a different AWS Region. For troubleshooting steps, see Check the AWS Region your AWS CLI command is using.
Back to top

Possible cause: Your TLS version needs to be updated 
*Example error text:*

```
$ aws s3 ls
[SSL: UNSAFE_LEGACY_RENEGOTIATION_DISABLED] unsafe legacy renegotiation disabled
```
The AWS service is using a version of TLS that is incompatible with your device's TLS version. To resolve this issue, update to a supported TLS version. For more information, see [Enforcing a minimum version of TLS for the AWS CLI](by-subject/aws-cli/cli/aws-cli-cli-latest-userguide-cli-security-enforcing-tls.md).
Back to top
