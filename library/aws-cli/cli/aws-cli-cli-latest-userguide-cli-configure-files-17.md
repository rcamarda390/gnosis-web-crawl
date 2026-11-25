---
title: "Configuration and credential file settings in the AWS CLI: Global settings (cont. 13)"
category: cli
audience: agent
tags: ["aws-cli"]
source_url: https://docs.aws.amazon.com/cli/latest/userguide/cli-configure-files.md
last_reviewed: 2026-11-25
verified_against: "AWS CLI v2 user guide snapshot 2026-11-25"
task: "Use Configuration and credential file settings in the AWS CLI: Global settings (cont. 13)."
relates_to:
  - by-subject/aws-cli/cli/aws-cli-cli-latest-userguide-cli-configure-files.md
  - by-subject/aws-cli/cli/aws-cli-cli-latest-userguide-cli-configure-files-16.md
  - by-subject/aws-cli/cli/aws-cli-cli-latest-userguide-cli-configure-files-18.md
---

# Configuration and credential file settings in the AWS CLI

> Source: https://docs.aws.amazon.com/cli/latest/userguide/cli-configure-files.md · Verified against: AWS CLI v2 user guide snapshot 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use Configuration and credential file settings in the AWS CLI: Global settings (cont. 13).

## Global settings (cont. 13)

sdk_ua_app_id
A single AWS account can be used by multiple customer applications to make calls to AWS services. Application ID identifies which source application made a set of calls using an AWS service. AWS SDKs and services don't use or interpret this value other than to surface it back in customer communications. For example, this value can be included in operational emails to uniquely identify which of your applications is associated with the notification.
The Application ID is a string with maximum length of 50 characters. Letters, numbers and the following special characters are allowed: ! $ % & * + - . , ^ _  | ~` By default, no value is assigned.

```
sdk_ua_app_id = {{prod1}}
```
This setting can be overwritten by using the [AWS_SDK_UA_APP_ID](by-subject/aws-cli/cli/aws-cli-cli-latest-userguide-cli-configure-envvars.md) environment variable. You can't set this value as a command line parameter.

sigv4a_signing_region_set
Specifies the regions to use when signing with SigV4a using a comma-delimited list. If this variable is not set, the AWS CLI uses the default used by the AWS service. If the AWS service has no default, the request signature becomes valid in all regions using a value of *.

```
sigv4a_signing_region_set = {{us-west-2, us-east-1}}
```
For more information on SigV4a, see [AWS Signature Version 4 for API requests](https://docs.aws.amazon.com/IAM/latest/UserGuide/reference_sigv.html) in the *IAM User Guide*
This setting can be overwritten by using the [AWS_SIGV4A_SIGNING_REGION_SET](by-subject/aws-cli/cli/aws-cli-cli-latest-userguide-cli-configure-envvars.md) environment variable. You can't set this value as a command line parameter.

source\_profile
Specifies a named profile with long-term credentials that the AWS CLI can use to assume a role that you specified with the role_arn parameter. You cannot specify both source_profile and credential_source in the same profile.

```
source_profile = {{production-profile}}
```

## Global settings (cont. 14)

sso\_account\_id
Specifies the AWS account ID that contains the IAM role with the permission that you want to grant to the associated IAM Identity Center user.
This setting does not have an environment variable or command line option.

```
sso_account_id = 123456789012
```

sso\_region 
Specifies the AWS Region that contains the AWS access portal host. This is separate from, and can be a different Region than the default CLI region parameter.
This setting does not have an environment variable or command line option.

```
sso_region = us_west-2
```

sso\_registration\_scopes 
A comma-delimited list of scopes to be authorized for the sso-session. Scopes authorize access to IAM Identity Center bearer token authorized endpoints. A valid scope is a string, such as sso:account:access. This setting isn't applicable to the legacy non-refreshable configuration.

```
sso_registration_scopes = sso:account:access
```

sso\_role\_name 
Specifies the friendly name of the IAM role that defines the user's permissions when using this profile.
This setting does not have an environment variable or command line option.

```
sso_role_name = ReadAccess
```

sso\_start\_url
Specifies the URL that points to the organization's AWS access portal. The AWS CLI uses this URL to establish a session with the IAM Identity Center service to authenticate its users. To find your AWS access portal URL, use one of the following:
+ Open your invitation email, the AWS access portal URL is listed.
+ Open the AWS IAM Identity Center console at [https://console.aws.amazon.com/singlesignon/](https://console.aws.amazon.com/singlesignon/). The AWS access portal URL is listed in your settings.
This setting does not have an environment variable or command line option.

```
sso_start_url = {{https://my-sso-portal.awsapps.com/start}}
```
