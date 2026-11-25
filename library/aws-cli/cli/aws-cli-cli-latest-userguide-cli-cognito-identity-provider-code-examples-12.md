---
title: "Amazon Cognito Identity Provider examples using AWS CLI: create-identity-provider"
category: cli
audience: agent
tags: ["aws-cli"]
source_url: https://docs.aws.amazon.com/cli/latest/userguide/cli_cognito-identity-provider_code_examples.md
last_reviewed: 2026-11-25
verified_against: "AWS CLI v2 user guide snapshot 2026-11-25"
task: "Use Amazon Cognito Identity Provider examples using AWS CLI: create-identity-provider."
relates_to:
  - by-subject/aws-cli/cli/aws-cli-cli-latest-userguide-cli-cognito-identity-provider-code-examples.md
  - by-subject/aws-cli/cli/aws-cli-cli-latest-userguide-cli-cognito-identity-provider-code-examples-11.md
  - by-subject/aws-cli/cli/aws-cli-cli-latest-userguide-cli-cognito-identity-provider-code-examples-13.md
---

# Amazon Cognito Identity Provider examples using AWS CLI

> Source: https://docs.aws.amazon.com/cli/latest/userguide/cli_cognito-identity-provider_code_examples.md · Verified against: AWS CLI v2 user guide snapshot 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use Amazon Cognito Identity Provider examples using AWS CLI: create-identity-provider.

## create-identity-provider

<a name="cognito-identity-provider_CreateIdentityProvider_cli_topic"></a>

The following code example shows how to use create-identity-provider.

AWS CLI
Example 1: To create a user pool SAML identity provider (IdP) with a metadata URL
The following create-identity-provider example creates a new SAML IdP with metadata from a public URL, attribute mapping, and two identifiers.

```
aws cognito-idp create-identity-provider \
    --user-pool-id {{us-west-2_EXAMPLE}} \
    --provider-name {{MySAML}} \
    --provider-type {{SAML}} \
    --provider-details {{IDPInit=true,IDPSignout=true,EncryptedResponses=true,MetadataURL=https://auth.example.com/sso/saml/metadata,RequestSigningAlgorithm=rsa-sha256}} \
    --attribute-mapping {{email=emailaddress,phone_number=phone,custom:111=department}} \
    --idp-identifiers {{CorpSAML}} {{WestSAML}}
```
Output:

## create-identity-provider (cont. 1)

```
{
    "IdentityProvider": {
        "UserPoolId": "us-west-2_EXAMPLE",
        "ProviderName": "MySAML",
        "ProviderType": "SAML",
        "ProviderDetails": {
            "ActiveEncryptionCertificate": "MIICvTCCAaEXAMPLE",
            "EncryptedResponses": "true",
            "IDPInit": "true",
            "IDPSignout": "true",
            "MetadataURL": "https://auth.example.com/sso/saml/metadata",
            "RequestSigningAlgorithm": "rsa-sha256",
            "SLORedirectBindingURI": "https://auth.example.com/slo/saml",
            "SSORedirectBindingURI": "https://auth.example.com/sso/saml"
        },
        "AttributeMapping": {
            "custom:111": "department",
            "emailaddress": "email",
            "phone": "phone_number"
        },
        "IdpIdentifiers": [
            "CorpSAML",
            "WestSAML"
        ],
        "LastModifiedDate": 1726853833.977,
        "CreationDate": 1726853833.977
    }
}
```
For more information, see [Adding user pool sign-in through a third party](https://docs.aws.amazon.com/cognito/latest/developerguide/cognito-user-pools-identity-federation.html) in the *Amazon Cognito Developer Guide*.
Example 2: To create a user pool SAML identity provider (IdP) with a metadata file
The following create-identity-provider example creates a new SAML IdP with metadata from a file, attribute mapping, and two identifiers. File syntax can differ between operating systems in the --provider-details parameter. It's easiest to create a JSON input file for this operation.

```
aws cognito-idp create-identity-provider \
    --cli-input-json {{file://SAML-identity-provider.json}}
```
Contents of SAML-identity-provider.json:
