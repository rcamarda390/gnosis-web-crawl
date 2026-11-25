---
title: "Amazon Redshift examples using AWS CLI: describe-cluster-parameter-groups"
category: cli
audience: agent
tags: ["aws-cli"]
source_url: https://docs.aws.amazon.com/cli/latest/userguide/cli_redshift_code_examples.md
last_reviewed: 2026-11-25
verified_against: "AWS CLI v2 user guide snapshot 2026-11-25"
task: "Use Amazon Redshift examples using AWS CLI: describe-cluster-parameter-groups."
relates_to:
  - by-subject/aws-cli/cli/aws-cli-cli-latest-userguide-cli-redshift-code-examples.md
  - by-subject/aws-cli/cli/aws-cli-cli-latest-userguide-cli-redshift-code-examples-12.md
  - by-subject/aws-cli/cli/aws-cli-cli-latest-userguide-cli-redshift-code-examples-14.md
---

# Amazon Redshift examples using AWS CLI

> Source: https://docs.aws.amazon.com/cli/latest/userguide/cli_redshift_code_examples.md · Verified against: AWS CLI v2 user guide snapshot 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use Amazon Redshift examples using AWS CLI: describe-cluster-parameter-groups.

## describe-cluster-parameter-groups

<a name="redshift_DescribeClusterParameterGroups_cli_topic"></a>

The following code example shows how to use describe-cluster-parameter-groups.

AWS CLI
To get a description of all cluster parameter groups
The following describe-cluster-parameter-groups example returns a description of all cluster parameter groups for the account, with column headers. By default, the output is in JSON format.

```
aws redshift describe-cluster-parameter-groups
```
Output:

```
{
    "ParameterGroups": [
        {
            "ParameterGroupFamily": "redshift-1.0",
            "Description": "My first cluster parameter group",
            "ParameterGroupName": "myclusterparametergroup"
        }
    ]
}
```
You can also obtain the same information in text format using the --output text option.

```
aws redshift describe-cluster-parameter-groups \
    --output {{text}}
```
Output:

```
redshift-1.0        My first cluster parameter group        myclusterparametergroup
```
For more information, see [Amazon Redshift parameter groups](https://docs.aws.amazon.com/redshift/latest/mgmt/working-with-parameter-groups.html) in the *Amazon Redshift Management Guide*.
+  For API details, see [DescribeClusterParameterGroups](https://awscli.amazonaws.com/v2/documentation/api/latest/reference/redshift/describe-cluster-parameter-groups.html) in *AWS CLI Command Reference*.

## describe-cluster-parameters

<a name="redshift_DescribeClusterParameters_cli_topic"></a>

The following code example shows how to use describe-cluster-parameters.

AWS CLI
To retrieve the parameters for a specified cluster parameter group
The following describe-cluster-parameters example retrieves the parameters for the named parameter group. By default, the output is in JSON format.

```
aws redshift describe-cluster-parameters \
    --parameter-group-name {{myclusterparametergroup}}
```
Output:

```
{
    "Parameters": [
        {
            "Description": "Sets the display format for date and time values.",
            "DataType": "string",
            "IsModifiable": true,
            "Source": "engine-default",
            "ParameterValue": "ISO, MDY",
            "ParameterName": "datestyle"
        },
        {
            "Description": "Sets the number of digits displayed for floating-point values",
            "DataType": "integer",
            "IsModifiable": true,
            "AllowedValues": "-15-2",
            "Source": "engine-default",
            "ParameterValue": "0",
            "ParameterName": "extra_float_digits"
        }
    ]
}
```
You can also obtain the same information in text format using the --output text option.

```
aws redshift describe-cluster-parameters \
    --parameter-group-name {{myclusterparametergroup}} \
    --output {{text}}
```
Output:

## describe-cluster-parameters (cont. 1)

```
RESPONSEMETADATA    a1b2c3d4-5678-90ab-cdef-EXAMPLE11111
Sets the display format for date and time values.   string  True    engine-default  ISO, MDY        datestyle
Sets the number of digits displayed for floating-point values       integer True    -15-2   engine-default  0       extra_float_digits
This parameter applies a user-defined label to a group of queries that are run during the same session..    string  True    engine-default  default query_group
require ssl for all databaseconnections     boolean True    true,false      engine-default  false   require_ssl
Sets the schema search order for names that are not schema-qualified.       string  True    engine-default  $user, public   search_path
Aborts any statement that takes over the specified number of milliseconds.  integer True    engine-default  0       statement_timeout
wlm json configuration      string  True    engine-default  \[{"query_concurrency":5}]      wlm_json_configuration
```
For more information, see [Amazon Redshift parameter groups](https://docs.aws.amazon.com/redshift/latest/mgmt/working-with-parameter-groups.html) in the *Amazon Redshift Management Guide*.
+  For API details, see [DescribeClusterParameters](https://awscli.amazonaws.com/v2/documentation/api/latest/reference/redshift/describe-cluster-parameters.html) in *AWS CLI Command Reference*.
