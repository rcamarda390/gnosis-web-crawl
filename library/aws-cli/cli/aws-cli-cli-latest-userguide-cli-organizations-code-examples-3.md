---
title: "Organizations examples using AWS CLI: create-account"
category: cli
audience: agent
tags: ["aws-cli"]
source_url: https://docs.aws.amazon.com/cli/latest/userguide/cli_organizations_code_examples.md
last_reviewed: 2026-11-25
verified_against: "AWS CLI v2 user guide snapshot 2026-11-25"
task: "Use Organizations examples using AWS CLI: create-account."
relates_to:
  - by-subject/aws-cli/cli/aws-cli-cli-latest-userguide-cli-organizations-code-examples.md
  - by-subject/aws-cli/cli/aws-cli-cli-latest-userguide-cli-organizations-code-examples-2.md
  - by-subject/aws-cli/cli/aws-cli-cli-latest-userguide-cli-organizations-code-examples-4.md
---

# Organizations examples using AWS CLI

> Source: https://docs.aws.amazon.com/cli/latest/userguide/cli_organizations_code_examples.md · Verified against: AWS CLI v2 user guide snapshot 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use Organizations examples using AWS CLI: create-account.

## create-account

<a name="organizations_CreateAccount_cli_topic"></a>

The following code example shows how to use create-account.

AWS CLI
To create a member account that is automatically part of the organization
The following create-account example creates a member account in an organization. The member account is configured with the name Production Account and the email address of susan@example.com. Organizations automatically creates an IAM role using the default name of OrganizationAccountAccessRole because the roleName parameter is not specified. Also, the setting that allows IAM users or roles with sufficient permissions to access account billing data is set to the default value of ALLOW because the IamUserAccessToBilling parameter is not specified. Organizations automatically sends Susan a "Welcome to AWS" email. The output shows that the request status is IN_PROGRESS.

```
aws organizations create-account \
    --email {{susan@example.com}} \
    --account-name {{"Production Account"}}
```
Output:

```
{
    "CreateAccountStatus": {
        "State": "IN_PROGRESS",
        "Id": "car-examplecreateaccountrequestid111"
    }
}
```
You can later query the current status of the request by providing the Id response value to the describe-create-account-status command as the value for the create-account-request-id parameter.
For more information, see [Creating a member account in an organization with AWS Organizations](https://docs.aws.amazon.com/organizations/latest/userguide/orgs_manage_accounts_create.html) in the *AWS Organizations User Guide*.
+  For API details, see [CreateAccount](https://awscli.amazonaws.com/v2/documentation/api/latest/reference/organizations/create-account.html) in *AWS CLI Command Reference*.

## create-organization

<a name="organizations_CreateOrganization_cli_topic"></a>

The following code example shows how to use create-organization.

AWS CLI
Example 1: To create a new organization
The following create-organization example creates an organization using credentials from Bill's account 111111111111. The account becomes the master account in the new organization. Because he does not specify a features set, the new organization defaults to all features enabled and service control policies are enabled on the root.

```
aws organizations create-organization
```
Output:

```
{
    "Organization": {
        "AvailablePolicyTypes": [
            {
                "Status": "ENABLED",
                "Type": "SERVICE_CONTROL_POLICY"
            }
        ],
        "MasterAccountId": "123456789012",
        "MasterAccountArn": "arn:aws:organizations::123456789012:account/o-exampleorgid/123456789012",
        "MasterAccountEmail": "bill@example.com",
        "FeatureSet": "ALL",
        "Id": "o-exampleorgid",
        "Arn": "arn:aws:organizations::123456789012:organization/o-exampleorgid"
    }
}
```
For more information, see [Creating an organization with AWS Organizations](https://docs.aws.amazon.com/organizations/latest/userguide/orgs_manage_org_create.html) in the *AWS Organizations User Guide*.
Example 2: To create a new organization with only consolidated billing features enabled
The following create-organization example creates an organization that supports only the consolidated billing features.

```
aws organizations create-organization \
    --feature-set {{CONSOLIDATED_BILLING}}
```
Output:
