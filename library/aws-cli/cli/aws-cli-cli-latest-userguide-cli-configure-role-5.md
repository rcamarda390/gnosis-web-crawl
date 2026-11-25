---
title: "Using an IAM role in the AWS CLI: Specifying a role session name for easier auditing"
category: cli
audience: agent
tags: ["aws-cli"]
source_url: https://docs.aws.amazon.com/cli/latest/userguide/cli-configure-role.md
last_reviewed: 2026-11-25
verified_against: "AWS CLI v2 user guide snapshot 2026-11-25"
task: "Use Using an IAM role in the AWS CLI: Specifying a role session name for easier auditing."
relates_to:
  - by-subject/aws-cli/cli/aws-cli-cli-latest-userguide-cli-configure-role.md
  - by-subject/aws-cli/cli/aws-cli-cli-latest-userguide-cli-configure-role-4.md
  - by-subject/aws-cli/cli/aws-cli-cli-latest-userguide-cli-configure-role-6.md
---

# Using an IAM role in the AWS CLI

> Source: https://docs.aws.amazon.com/cli/latest/userguide/cli-configure-role.md · Verified against: AWS CLI v2 user guide snapshot 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use Using an IAM role in the AWS CLI: Specifying a role session name for easier auditing.

## Specifying a role session name for easier auditing

<a name="cli-configure-role-session-name"></a>

When many individuals share a role, auditing becomes more of a challenge. You want to associate each operation invoked with the individual who invoked the action. However, when the individual uses a role, the assumption of the role by the individual is a separate action from the invoking of an operation, and you must manually correlate the two.

You can simplify this by specifying unique role session names when users assume a role. You do this by adding a role_session_name parameter to each named profile in the config file that specifies a role. The role_session_name value is passed to the AssumeRole operation and becomes part of the ARN for the role session. It is also included in the AWS CloudTrail logs for all logged operations.

For example, you could create a role-based profile as follows.

```INI
[profile namedsessionrole]
role_arn = arn:aws:iam::{{234567890123}}:role/{{SomeRole}}
source_profile = default
role_session_name = {{Session_Maria_Garcia}}
```

This results in the role session having the following ARN.

```NONE
arn:aws:iam::{{234567890123}}:assumed-role/{{SomeRole}}/{{Session_Maria_Garcia}}
```

Also, all AWS CloudTrail logs include the role session name in the information captured for each operation.

## Assume role with web identity

<a name="cli-configure-role-oidc"></a>

You can configure a profile to indicate that the AWS CLI should assume a role using [web identity federation and Open ID Connect (OIDC)](https://docs.aws.amazon.com/IAM/latest/UserGuide/id_roles_providers_oidc.html). When you specify this in a profile, the AWS CLI automatically makes the corresponding AWS STS AssumeRoleWithWebIdentity call for you.

Note
When you specify a profile that uses an IAM role, the AWS CLI makes the appropriate calls to retrieve temporary credentials. These credentials are stored in ~/.aws/cli/cache. Subsequent AWS CLI commands that specify the same profile use the cached temporary credentials until they expire. At that point, the AWS CLI automatically refreshes the credentials.

To retrieve and use temporary credentials using web identity federation, you can specify the following configuration values in a shared profile.

[role\_arn](by-subject/aws-cli/cli/aws-cli-cli-latest-userguide-cli-configure-role.md)
Specifies the ARN of the role to assume.

web\_identity\_token\_file
Specifies the path to a file which contains an OAuth 2.0 access token or OpenID Connect ID token that is provided by the identity provider. The AWS CLI loads this file and passes its content as the WebIdentityToken argument of the AssumeRoleWithWebIdentity operation.

role\_session\_name
Specifies an optional name applied to this assume-role session.

The following is an example of the minimal amount of configuration needed to configure an assume role with web identity profile.

```
# In ~/.aws/config

[profile web-identity]
role_arn=arn:aws:iam:{{123456789012}}:role/{{RoleNameToAssume}}
web_identity_token_file={{/path/to/a/token}}
```

You can also provide this configuration by using [environment variables](by-subject/aws-cli/cli/aws-cli-cli-latest-userguide-cli-configure-envvars.md).

AWS\_ROLE\_ARN
The ARN of the role to assume.

AWS\_WEB\_IDENTITY\_TOKEN\_FILE
The path to the web identity token file.

AWS\_ROLE\_SESSION\_NAME
The name applied to this assume-role session.

## Assume role with web identity (cont. 1)

Note
These environment variables currently apply only to the assume role with web identity provider. They don't apply to the general assume role provider configuration.
