---
title: "Amazon EC2 examples using AWS CLI: get-network-insights-access-scope-content"
category: cli
audience: agent
tags: ["aws-cli"]
source_url: https://docs.aws.amazon.com/cli/latest/userguide/cli_ec2_code_examples.md
last_reviewed: 2026-11-25
verified_against: "AWS CLI v2 user guide snapshot 2026-11-25"
task: "Use Amazon EC2 examples using AWS CLI: get-network-insights-access-scope-content."
relates_to:
  - by-subject/aws-cli/cli/aws-cli-cli-latest-userguide-cli-ec2-code-examples.md
  - by-subject/aws-cli/cli/aws-cli-cli-latest-userguide-cli-ec2-code-examples-245.md
  - by-subject/aws-cli/cli/aws-cli-cli-latest-userguide-cli-ec2-code-examples-247.md
---

# Amazon EC2 examples using AWS CLI

> Source: https://docs.aws.amazon.com/cli/latest/userguide/cli_ec2_code_examples.md · Verified against: AWS CLI v2 user guide snapshot 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use Amazon EC2 examples using AWS CLI: get-network-insights-access-scope-content.

## get-network-insights-access-scope-content

<a name="ec2_GetNetworkInsightsAccessScopeContent_cli_topic"></a>

The following code example shows how to use get-network-insights-access-scope-content.

AWS CLI
To get Network Insights access scope content
The following get-network-insights-access-scope-content example gets the content of the selected scope analysis ID in your AWS account.

```
aws ec2 get-network-insights-access-scope-content \
    --network-insights-access-scope-id {{nis-123456789222}}
```
Output:

```
{
    "NetworkInsightsAccessScopeContent": {
        "NetworkInsightsAccessScopeId": "nis-123456789222",
        "MatchPaths": [
            {
                "Source": {
                    "ResourceStatement": {
                        "ResourceTypes": [
                            "AWS::EC2::NetworkInterface"
                        ]
                    }
                },
                "Destination": {
                    "ResourceStatement": {
                        "ResourceTypes": [
                            "AWS::EC2::InternetGateway"
                        ]
                    }
                }
            }
        ]
    }
}
```
For more information, see [Getting started with Network Access Analyzer using the AWS CLI](https://docs.aws.amazon.com/vpc/latest/network-access-analyzer/getting-started-cli.html) in the *Network Access Analyzer Guide*.
+  For API details, see [GetNetworkInsightsAccessScopeContent](https://awscli.amazonaws.com/v2/documentation/api/latest/reference/ec2/get-network-insights-access-scope-content.html) in *AWS CLI Command Reference*.

## get-password-data

<a name="ec2_GetPasswordData_cli_topic"></a>

The following code example shows how to use get-password-data.

AWS CLI
Example 1: To get the encrypted password
The following get-password-data example gets the encrypted password.

```
aws ec2 get-password-data \
    --instance-id {{i-1234567890abcdef0}}
```
Output:

```
{
    "InstanceId": "i-1234567890abcdef0",
    "Timestamp": "2013-08-07T22:18:38.000Z",
    "PasswordData": "gSlJFq+VpcZXqy+iktxMF6NyxQ4qCrT4+gaOuNOenX1MmgXPTj7XEXAMPLEUQ+YeFfb+L1U4C4AKv652Ux1iRB3CPTYP7WmU3TUnhsuBd+p6LVk7T2lKUml6OXbk6WPW1VYYm/TRPB1e1DQ7PY4an/DgZT4mwcpRFigzhniQgDDeO1InvSDcwoUTwNs0Y1S8ouri2W4n5GNlriM3Q0AnNVelVz/53TkDtxbNoU606M1gK9zUWSxqEgwvbV2j8c5rP0WCuaMWSFl4ziDu4bd7q+4RSyi8NUsVWnKZ4aEZffuDPGzKrF5yLlf3etP2L4ZR6CvG7K1hx7VKOQVN32Dajw=="
}
```
For more information, see [Connect to your Windows instance using RDP](https://docs.aws.amazon.com/AWSEC2/latest/UserGuide/connecting_to_windows_instance.html) in the *Amazon EC2 User Guide*.
Example 2: To get the decrypted password
The following get-password-data example gets the decrypted password.

```
aws ec2 get-password-data \
    --instance-id {{i-1234567890abcdef0}} \
    --priv-launch-key C:\Keys\MyKeyPair.pem
```
Output:

```
{
    "InstanceId": "i-1234567890abcdef0",
    "Timestamp": "2013-08-30T23:18:05.000Z",
    "PasswordData": "&ViJ652e*u"
}
```
For more information, see [Connect to your Windows instance using RDP](https://docs.aws.amazon.com/AWSEC2/latest/UserGuide/connecting_to_windows_instance.html) in the *Amazon EC2 User Guide*.
+  For API details, see [GetPasswordData](https://awscli.amazonaws.com/v2/documentation/api/latest/reference/ec2/get-password-data.html) in *AWS CLI Command Reference*.

## get-reserved-instances-exchange-quote

<a name="ec2_GetReservedInstancesExchangeQuote_cli_topic"></a>

The following code example shows how to use get-reserved-instances-exchange-quote.

AWS CLI
To get a quote for exchanging a Convertible Reserved Instance
The following get-reserved-instances-exchange-quote example gets the exchange information for the specified Convertible Reserved Instances.

```
aws ec2 get-reserved-instances-exchange-quote \
    --reserved-instance-ids {{a1b2c3d4-5678-90ab-cdef-EXAMPLE11111}} \
    --target-configurations {{OfferingId=6fea5434-b379-434c-b07b-a7abexample}}
```
Output:
