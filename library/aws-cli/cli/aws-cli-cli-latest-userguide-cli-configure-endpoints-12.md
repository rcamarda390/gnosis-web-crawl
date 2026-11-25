---
title: "Using endpoints in the AWS CLI: Service-specific endpoints: List of service-specific identifiers (cont. 16)"
category: cli
audience: agent
tags: ["aws-cli"]
source_url: https://docs.aws.amazon.com/cli/latest/userguide/cli-configure-endpoints.md
last_reviewed: 2026-11-25
verified_against: "AWS CLI v2 user guide snapshot 2026-11-25"
task: "Use Using endpoints in the AWS CLI: Service-specific endpoints: List of service-specific identifiers (cont. 16)."
relates_to:
  - by-subject/aws-cli/cli/aws-cli-cli-latest-userguide-cli-configure-endpoints.md
  - by-subject/aws-cli/cli/aws-cli-cli-latest-userguide-cli-configure-endpoints-11.md
  - by-subject/aws-cli/cli/aws-cli-cli-latest-userguide-cli-configure-endpoints-13.md
---

# Using endpoints in the AWS CLI

> Source: https://docs.aws.amazon.com/cli/latest/userguide/cli-configure-endpoints.md · Verified against: AWS CLI v2 user guide snapshot 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use Using endpoints in the AWS CLI: Service-specific endpoints: List of service-specific identifiers (cont. 16).

## Service-specific endpoints: List of service-specific identifiers (cont. 16)

| serviceId | Service identifier key for shared AWS config file | AWS_ENDPOINT_URL_<SERVICE> environment variable |
| --- | --- | --- |
|  Translate  |  translate  |  AWS\_ENDPOINT\_URL\_TRANSLATE  |
|  TrustedAdvisor  |  trustedadvisor  |  AWS\_ENDPOINT\_URL\_TRUSTEDADVISOR  |
|  VerifiedPermissions  |  verifiedpermissions  |  AWS\_ENDPOINT\_URL\_VERIFIEDPERMISSIONS  |
|  Voice ID  |  voice\_id  |  AWS\_ENDPOINT\_URL\_VOICE\_ID  |
|  VPC Lattice  |  vpc\_lattice  |  AWS\_ENDPOINT\_URL\_VPC\_LATTICE  |
|  WAF  |  waf  |  AWS\_ENDPOINT\_URL\_WAF  |
|  WAF Regional  |  waf\_regional  |  AWS\_ENDPOINT\_URL\_WAF\_REGIONAL  |
|  WAFV2  |  wafv2  |  AWS\_ENDPOINT\_URL\_WAFV2  |
|  WellArchitected  |  wellarchitected  |  AWS\_ENDPOINT\_URL\_WELLARCHITECTED  |
|  Wisdom  |  wisdom  |  AWS\_ENDPOINT\_URL\_WISDOM  |
|  WorkDocs  |  workdocs  |  AWS\_ENDPOINT\_URL\_WORKDOCS  |
|  WorkLink  |  worklink  |  AWS\_ENDPOINT\_URL\_WORKLINK  |
|  WorkMail  |  workmail  |  AWS\_ENDPOINT\_URL\_WORKMAIL  |
|  WorkMailMessageFlow  |  workmailmessageflow  |  AWS\_ENDPOINT\_URL\_WORKMAILMESSAGEFLOW  |
|  WorkSpaces  |  workspaces  |  AWS\_ENDPOINT\_URL\_WORKSPACES  |
|  WorkSpaces Thin Client  |  workspaces\_thin\_client  |  AWS\_ENDPOINT\_URL\_WORKSPACES\_THIN\_CLIENT  |
|  WorkSpaces Web  |  workspaces\_web  |  AWS\_ENDPOINT\_URL\_WORKSPACES\_WEB  |
|  XRay  |  xray  |  AWS\_ENDPOINT\_URL\_XRAY  |

## Account-based endpoints

<a name="endpoints-accountid"></a>

Account-based endpoints can be specified in the following ways:
+ Environment variables
  + AWS\_ACCOUNT\_ID - Specifies the AWS account-based endpoint ID to use for calls to supported AWS services.

#### [ Linux or macOS ]

    ```
    $ export AWS_ACCOUNT_ID={{<account-id>}}
    ```

#### [ Windows Command Prompt ]

    To set for all sessions

    ```
    C:\> setx AWS_ACCOUNT_ID {{<account-id>}}
    ```

    To set for current session only

    ```
    C:\> set AWS_ACCOUNT_ID={{<account-id>}}
    ```

#### [ PowerShell ]

    ```
    PS C:\> $Env:AWS_ACCOUNT_ID="{{<account-id>}}"
    ```

  + AWS\_ACCOUNT\_ID\_ENDPOINT\_MODE - Specifies whether to use AWS account-based endpoint IDs for calls to supported AWS services. Can be set to preferred, disabled, or required. Default value is preferred.

#### [ Linux or macOS ]

    ```
    $ export AWS_ACCOUNT_ID_ENDPOINT_MODE={{preferred}}
    ```

#### [ Windows Command Prompt ]

    To set for all sessions

    ```
    C:\> setx AWS_ACCOUNT_ID_ENDPOINT_MODE {{preferred}}
    ```

    To set for current session only

    ```
    C:\> set AWS_ACCOUNT_ID_ENDPOINT_MODE={{preferred}}
    ```

#### [ PowerShell ]

    ```
    PS C:\> $Env:AWS_ACCOUNT_ID_ENDPOINT_MODE="{{preferred}}"
    ```

+ The config file:
  + aws\_account\_id - Specifies the AWS account-based endpoint ID to use for calls to supported AWS services.

    ```
    aws_account_id = {{<account-id>}}
    ```
  + account\_id\_endpoint\_mode - Specifies whether to use AWS account-based endpoint IDs for calls to supported AWS services. Can be set to preferred, disabled, or required. Default value is preferred.

    ```
    account_id_endpoint_mode = {{preferred}}
    ```

## Account-based endpoints (cont. 1)

Account-based endpoints help ensure high performance and scalability by using your AWS account ID to streamline the routing of AWS service requests for services that support this feature. When you use a credential provider and a service that supports account-based endpoints, the AWS CLI automatically constructs and uses an account-based endpoint instead of a regional endpoint.

Account-based endpoints use the following format, where <account-id> is replaced with your AWS account ID and <region> is replaced with your AWS Region:

```
https://{{<account-id>}}.myservice.{{<region>}}.amazonaws.com
```

By default in the AWS CLI, the account-based endpoint mode is set to preferred.
