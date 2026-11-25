---
title: "IAM examples using AWS CLI: update-role"
category: cli
audience: agent
tags: ["aws-cli"]
source_url: https://docs.aws.amazon.com/cli/latest/userguide/cli_iam_code_examples.md
last_reviewed: 2026-11-25
verified_against: "AWS CLI v2 user guide snapshot 2026-11-25"
task: "Use IAM examples using AWS CLI: update-role."
relates_to:
  - by-subject/aws-cli/cli/aws-cli-cli-latest-userguide-cli-iam-code-examples.md
  - by-subject/aws-cli/cli/aws-cli-cli-latest-userguide-cli-iam-code-examples-56.md
  - by-subject/aws-cli/cli/aws-cli-cli-latest-userguide-cli-iam-code-examples-58.md
---

# IAM examples using AWS CLI

> Source: https://docs.aws.amazon.com/cli/latest/userguide/cli_iam_code_examples.md · Verified against: AWS CLI v2 user guide snapshot 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use IAM examples using AWS CLI: update-role.

## update-role

<a name="iam_UpdateRole_cli_topic"></a>

The following code example shows how to use update-role.

AWS CLI
To change an IAM role's description or session duration
The following update-role example changes the description of the IAM role production-role to Main production role and sets the maximum session duration to 12 hours.

```
aws iam update-role \
    --role-name {{production-role}} \
    --description '{{Main production role}}' \
    --max-session-duration {{43200}}
```
This command produces no output.
For more information, see [IAM role management](https://docs.aws.amazon.com/IAM/latest/UserGuide/id_roles_manage.html) in the *AWS IAM User Guide*.
+  For API details, see [UpdateRole](https://awscli.amazonaws.com/v2/documentation/api/latest/reference/iam/update-role.html) in *AWS CLI Command Reference*.

## update-saml-provider

<a name="iam_UpdateSamlProvider_cli_topic"></a>

The following code example shows how to use update-saml-provider.

AWS CLI
To update the metadata document for an existing SAML provider
The following update-saml-provider example updates the SAML provider in IAM whose ARN is arn:aws:iam::123456789012:saml-provider/SAMLADFS with a new SAML metadata document from the file SAMLMetaData.xml.

```
aws iam update-saml-provider \
    --saml-metadata-document {{file://SAMLMetaData.xml}} \
    --saml-provider-arn {{arn:aws:iam::123456789012:saml-provider/SAMLADFS}}
```
Contents of SAMLMetaData.xml:

```
<?xml version="1.0" encoding="UTF-8"?>
<md:EntityDescriptor xmlns:md="urn:oasis:names:tc:SAML:2.0:metadata" entityID="https://adfs.example.com/adfs/services/trust">
    <md:IDPSSODescriptor protocolSupportEnumeration="urn:oasis:names:tc:SAML:2.0:protocol">
        <md:KeyDescriptor use="signing">
            <ds:KeyInfo xmlns:ds="http://www.w3.org/2000/09/xmldsig#">
                <ds:X509Data>
                    <ds:X509Certificate>MIIC8DCCAdigAwIBAgIQEXAMPLE...</ds:X509Certificate>
                </ds:X509Data>
            </ds:KeyInfo>
        </md:KeyDescriptor>
        <md:NameIDFormat>urn:oasis:names:tc:SAML:2.0:nameid-format:persistent</md:NameIDFormat>
        <md:NameIDFormat>urn:oasis:names:tc:SAML:1.1:nameid-format:emailAddress</md:NameIDFormat>
        <md:SingleSignOnService Binding="urn:oasis:names:tc:SAML:2.0:bindings:HTTP-Redirect" Location="https://adfs.example.com/adfs/ls/"/>
        <md:SingleSignOnService Binding="urn:oasis:names:tc:SAML:2.0:bindings:HTTP-POST" Location="https://adfs.example.com/adfs/ls/"/>
    </md:IDPSSODescriptor>
</md:EntityDescriptor>
```
Output:

## update-saml-provider (cont. 1)

```
{
    "SAMLProviderArn": "arn:aws:iam::123456789012:saml-provider/SAMLADFS"
}
```
For more information, see [Creating IAM SAML identity providers](https://docs.aws.amazon.com/IAM/latest/UserGuide/id_roles_providers_create_saml.html) in the *AWS IAM User Guide*.
+  For API details, see [UpdateSamlProvider](https://awscli.amazonaws.com/v2/documentation/api/latest/reference/iam/update-saml-provider.html) in *AWS CLI Command Reference*.
