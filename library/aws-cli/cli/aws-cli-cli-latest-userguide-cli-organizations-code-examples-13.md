---
title: "Organizations examples using AWS CLI: list-create-account-status"
category: cli
audience: agent
tags: ["aws-cli"]
source_url: https://docs.aws.amazon.com/cli/latest/userguide/cli_organizations_code_examples.md
last_reviewed: 2026-11-25
verified_against: "AWS CLI v2 user guide snapshot 2026-11-25"
task: "Use Organizations examples using AWS CLI: list-create-account-status."
relates_to:
  - by-subject/aws-cli/cli/aws-cli-cli-latest-userguide-cli-organizations-code-examples.md
  - by-subject/aws-cli/cli/aws-cli-cli-latest-userguide-cli-organizations-code-examples-12.md
  - by-subject/aws-cli/cli/aws-cli-cli-latest-userguide-cli-organizations-code-examples-14.md
---

# Organizations examples using AWS CLI

> Source: https://docs.aws.amazon.com/cli/latest/userguide/cli_organizations_code_examples.md · Verified against: AWS CLI v2 user guide snapshot 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use Organizations examples using AWS CLI: list-create-account-status.

## list-create-account-status

<a name="organizations_ListCreateAccountStatus_cli_topic"></a>

The following code example shows how to use list-create-account-status.

AWS CLI
Example 1: To retrieve a list of the account creation requests made in the current organization
The following list-create-account-status example requests a list of account creation requests for an organization that have completed successfully.

```
aws organizations list-create-account-status \
    --states {{SUCCEEDED}}
```
The output includes an array of objects with information about each request.
Output:

```
{
    "CreateAccountStatuses": [
        {
            "AccountId": "123456789333",
            "AccountName": "Developer Test Account",
            "CompletedTimestamp": 1481835812.143,
            "Id": "car-examplecreateaccountrequestid111",
            "RequestedTimestamp": 1481829432.531,
            "State": "SUCCEEDED"
        }
    ]
}
```
For more information, see [Creating a member account in an organization with AWS Organizations](https://docs.aws.amazon.com/organizations/latest/userguide/orgs_manage_accounts_create.html) in the *AWS Organizations User Guide*.
Example 2: To retrieve a list of the in progress account creation requests made in the current organization
The following list-create-account-status example gets a list of in-progress account creation requests for an organization.

```
aws organizations list-create-account-status \
    --states {{IN_PROGRESS}}
```
The output includes an array of objects with information about each request.
Output:

## list-create-account-status (cont. 1)

```
{
    "CreateAccountStatuses": [
        {
            "State": "IN_PROGRESS",
            "Id": "car-examplecreateaccountrequestid111",
            "RequestedTimestamp": 1481829432.531,
            "AccountName": "Production Account"
        }
    ]
}
```
For more information, see [Creating a member account in an organization with AWS Organizations](https://docs.aws.amazon.com/organizations/latest/userguide/orgs_manage_accounts_create.html) in the *AWS Organizations User Guide*.
+  For API details, see [ListCreateAccountStatus](https://awscli.amazonaws.com/v2/documentation/api/latest/reference/organizations/list-create-account-status.html) in *AWS CLI Command Reference*.

## list-handshakes-for-account

<a name="organizations_ListHandshakesForAccount_cli_topic"></a>

The following code example shows how to use list-handshakes-for-account.

AWS CLI
To retrieve a list of the handshakes sent to an account
The following list-handshakes-for-account example gets a list of all handshakes that are associated with the account of the credentials that were used to call the operation.

```
aws organizations list-handshakes-for-account
```
The output includes a list of handshake structures with information about each handshake including its current state.
Output:
