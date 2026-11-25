---
title: "IAM examples using AWS CLI: update-login-profile"
category: cli
audience: agent
tags: ["aws-cli"]
source_url: https://docs.aws.amazon.com/cli/latest/userguide/cli_iam_code_examples.md
last_reviewed: 2026-11-25
verified_against: "AWS CLI v2 user guide snapshot 2026-11-25"
task: "Use IAM examples using AWS CLI: update-login-profile."
relates_to:
  - by-subject/aws-cli/cli/aws-cli-cli-latest-userguide-cli-iam-code-examples.md
  - by-subject/aws-cli/cli/aws-cli-cli-latest-userguide-cli-iam-code-examples-55.md
  - by-subject/aws-cli/cli/aws-cli-cli-latest-userguide-cli-iam-code-examples-57.md
---

# IAM examples using AWS CLI

> Source: https://docs.aws.amazon.com/cli/latest/userguide/cli_iam_code_examples.md · Verified against: AWS CLI v2 user guide snapshot 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use IAM examples using AWS CLI: update-login-profile.

## update-login-profile

<a name="iam_UpdateLoginProfile_cli_topic"></a>

The following code example shows how to use update-login-profile.

AWS CLI
To update the password for an IAM user
The following update-login-profile example creates a new password for the IAM user named Bob.

```
aws iam update-login-profile \
    --user-name {{Bob}} \
    --password {{<password>}}
```
This command produces no output.
To set a password policy for the account, use the update-account-password-policy command. If the new password violates the account password policy, the command returns a PasswordPolicyViolation error.
If the account password policy allows them to, IAM users can change their own passwords using the change-password command.
Store the password in a secure place. If the password is lost, it cannot be recovered, and you must create a new one using the create-login-profile command.
For more information, see [Managing passwords for IAM users](https://docs.aws.amazon.com/IAM/latest/UserGuide/id_credentials_passwords_admin-change-user.html) in the *AWS IAM User Guide*.
+  For API details, see [UpdateLoginProfile](https://awscli.amazonaws.com/v2/documentation/api/latest/reference/iam/update-login-profile.html) in *AWS CLI Command Reference*.

## update-open-id-connect-provider-thumbprint

<a name="iam_UpdateOpenIdConnectProviderThumbprint_cli_topic"></a>

The following code example shows how to use update-open-id-connect-provider-thumbprint.

AWS CLI
To replace the existing list of server certificate thumbprints with a new list
The following update-open-id-connect-provider-thumbprint example updates the certificate thumbprint list for the OIDC provider whose ARN is arn:aws:iam::123456789012:oidc-provider/example.oidcprovider.com to use a new thumbprint.

```
aws iam update-open-id-connect-provider-thumbprint \
    --open-id-connect-provider-arn {{arn:aws:iam::123456789012:oidc-provider/example.oidcprovider.com}} \
    --thumbprint-list {{7359755EXAMPLEabc3060bce3EXAMPLEec4542a3}}
```
If your OIDC provider's discovery and JWKS endpoints use different certificates, include thumbprints for both endpoints in the --thumbprint-list value.
This command produces no output.
For more information, see [Creating OpenID Connect (OIDC) identity providers](https://docs.aws.amazon.com/IAM/latest/UserGuide/id_roles_providers_create_oidc.html) in the *AWS IAM User Guide*.
+  For API details, see [UpdateOpenIdConnectProviderThumbprint](https://awscli.amazonaws.com/v2/documentation/api/latest/reference/iam/update-open-id-connect-provider-thumbprint.html) in *AWS CLI Command Reference*.

## update-role-description

<a name="iam_UpdateRoleDescription_cli_topic"></a>

The following code example shows how to use update-role-description.

AWS CLI
To change an IAM role's description
The following update-role-description example changes the description of the IAM role production-role to Main production role.

```
aws iam update-role-description \
    --role-name {{production-role}} \
    --description '{{Main production role}}'
```
Output:

```
{
    "Role": {
        "Path": "/",
        "RoleName": "production-role",
        "RoleId": "AROA1234567890EXAMPLE",
        "Arn": "arn:aws:iam::123456789012:role/production-role",
        "CreateDate": "2017-12-06T17:16:37+00:00",
        "AssumeRolePolicyDocument": {
            "Version":"2012-10-17",
            "Statement": [
                {
                    "Effect": "Allow",
                    "Principal": {
                        "AWS": "arn:aws:iam::123456789012:root"
                    },
                    "Action": "sts:AssumeRole",
                    "Condition": {}
                }
            ]
        },
        "Description": "Main production role"
    }
}
```
For more information, see [IAM role management](https://docs.aws.amazon.com/IAM/latest/UserGuide/id_roles_manage.html) in the *AWS IAM User Guide*.
+  For API details, see [UpdateRoleDescription](https://awscli.amazonaws.com/v2/documentation/api/latest/reference/iam/update-role-description.html) in *AWS CLI Command Reference*.
