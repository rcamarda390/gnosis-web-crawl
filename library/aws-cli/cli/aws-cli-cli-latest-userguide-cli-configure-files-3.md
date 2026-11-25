---
title: "Configuration and credential file settings in the AWS CLI: Section type: sso-session"
category: cli
audience: agent
tags: ["aws-cli"]
source_url: https://docs.aws.amazon.com/cli/latest/userguide/cli-configure-files.md
last_reviewed: 2026-11-25
verified_against: "AWS CLI v2 user guide snapshot 2026-11-25"
task: "Use Configuration and credential file settings in the AWS CLI: Section type: sso-session."
relates_to:
  - by-subject/aws-cli/cli/aws-cli-cli-latest-userguide-cli-configure-files.md
  - by-subject/aws-cli/cli/aws-cli-cli-latest-userguide-cli-configure-files-2.md
  - by-subject/aws-cli/cli/aws-cli-cli-latest-userguide-cli-configure-files-4.md
---

# Configuration and credential file settings in the AWS CLI

> Source: https://docs.aws.amazon.com/cli/latest/userguide/cli-configure-files.md · Verified against: AWS CLI v2 user guide snapshot 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use Configuration and credential file settings in the AWS CLI: Section type: sso-session.

## Section type: sso-session

<a name="cli-configure-files-format-sso-session"></a>

The sso-session section of the config file is used to group configuration variables for acquiring SSO access tokens, which can then be used to acquire AWS credentials. The following settings are used:
+ (Required) sso\_start\_url
+ (Required) sso\_region
+ sso\_account\_id
+ sso\_role\_name
+ sso\_registration\_scopes

You define an sso-session section and associate it to a profile. sso_region and sso_start_url must be set within the sso-session section. Typically, sso_account_id and sso_role_name must be set in the profile section so that the SDK can request SSO credentials.

The following example configures the SDK to request SSO credentials and supports automated token refresh:

```
[profile {{dev}}]
sso_session = {{my-sso}}
sso_account_id = {{111122223333}}
sso_role_name = {{SampleRole}}

[sso-session {{my-sso}}]
sso_region = {{us-east-1}}
sso_start_url = {{https://my-sso-portal.awsapps.com/start}}
```

This also allows sso-session configurations to be reused across multiple profiles:

```
[profile {{dev}}]
sso_session = {{my-sso}}
sso_account_id = {{111122223333}}
sso_role_name = {{SampleRole}}

[profile {{prod}}]
sso_session = {{my-sso}}
sso_account_id = {{111122223333}}
sso_role_name = {{SampleRole2}}

[sso-session {{my-sso}}]
sso_region = {{us-east-1}}
sso_start_url = {{https://my-sso-portal.awsapps.com/start}}
```

However, sso_account_id and sso_role_name aren't required for all scenarios of SSO token configuration. If your application only uses AWS services that support bearer authentication, then traditional AWS credentials are not needed. Bearer authentication is an HTTP authentication scheme that uses security tokens called bearer tokens. In this scenario, sso_account_id and sso_role_name aren't required. See the individual guide for your AWS service to determine if it supports bearer token authorization.

## Section type: sso-session (cont. 1)

Additionally, registration scopes can be configured as part of a sso-session. Scope is a mechanism in OAuth 2.0 to limit an application's access to a user's account. An application can request one or more scopes, and the access token issued to the application will be limited to the scopes granted. These scopes define the permissions requested to be authorized for the registered OIDC client and access tokens retrieved by the client. The following example sets sso_registration_scopes to provide access for listing accounts/roles:

```
[sso-session {{my-sso}}]
sso_region = {{us-east-1}}
sso_start_url = {{https://my-sso-portal.awsapps.com/start}}
sso_registration_scopes = {{sso:account:access}}
```

The authentication token is cached to disk under the ~/.aws/sso/cache directory with a filename based on the session name.

For more information on this configuration type, see [Configuring IAM Identity Center authentication with the AWS CLI](by-subject/aws-cli/cli/aws-cli-cli-latest-userguide-cli-configure-sso.md).
