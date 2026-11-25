---
title: "Network Manager examples using AWS CLI: update-global-network"
category: cli
audience: agent
tags: ["aws-cli"]
source_url: https://docs.aws.amazon.com/cli/latest/userguide/cli_networkmanager_code_examples.md
last_reviewed: 2026-11-25
verified_against: "AWS CLI v2 user guide snapshot 2026-11-25"
task: "Use Network Manager examples using AWS CLI: update-global-network."
relates_to:
  - by-subject/aws-cli/cli/aws-cli-cli-latest-userguide-cli-networkmanager-code-examples.md
  - by-subject/aws-cli/cli/aws-cli-cli-latest-userguide-cli-networkmanager-code-examples-12.md
---

# Network Manager examples using AWS CLI

> Source: https://docs.aws.amazon.com/cli/latest/userguide/cli_networkmanager_code_examples.md · Verified against: AWS CLI v2 user guide snapshot 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use Network Manager examples using AWS CLI: update-global-network.

## update-global-network

<a name="networkmanager_UpdateGlobalNetwork_cli_topic"></a>

The following code example shows how to use update-global-network.

AWS CLI
To update a global network
The following update-global-network example updates the description for global network global-network-01231231231231231.

```
aws networkmanager update-global-network \
    --global-network-id {{global-network-01231231231231231}} \
    --description {{"Head offices"}}
```
Output:

```
{
    "GlobalNetwork": {
        "GlobalNetworkId": "global-network-01231231231231231",
        "GlobalNetworkArn": "arn:aws:networkmanager::123456789012:global-network/global-network-01231231231231231",
        "Description": "Head offices",
        "CreatedAt": 1575553525.0,
        "State": "UPDATING"
    }
}
```
For more information, see [Global Networks](https://docs.aws.amazon.com/vpc/latest/tgw/global-networks.html) in the *Transit Gateway Network Manager Guide*.
+  For API details, see [UpdateGlobalNetwork](https://awscli.amazonaws.com/v2/documentation/api/latest/reference/networkmanager/update-global-network.html) in *AWS CLI Command Reference*.

## update-link

<a name="networkmanager_UpdateLink_cli_topic"></a>

The following code example shows how to use update-link.

AWS CLI
To update a link
The following update-link example updates the bandwidth information for link link-11112222aaaabbbb1.

```
aws networkmanager update-link \
    --global-network-id {{global-network-01231231231231231}} \
    --link-id {{link-11112222aaaabbbb1}} \
    --bandwidth {{UploadSpeed=20,DownloadSpeed=20}}
```
Output:

```
{
    "Link": {
        "LinkId": "link-11112222aaaabbbb1",
        "LinkArn": "arn:aws:networkmanager::123456789012:link/global-network-01231231231231231/link-11112222aaaabbbb1",
        "GlobalNetworkId": "global-network-01231231231231231",
        "SiteId": "site-444555aaabbb11223",
        "Description": "VPN Link",
        "Type": "broadband",
        "Bandwidth": {
            "UploadSpeed": 20,
            "DownloadSpeed": 20
        },
        "Provider": "AnyCompany",
        "CreatedAt": 1575555811.0,
        "State": "UPDATING"
    }
}
```
For more information, see [Sites and links in AWS Global Networks for Transit Gateways](https://docs.aws.amazon.com/network-manager/latest/tgwnm/nm-sites.html) in the *Transit Gateway Network Manager Guide*.
+  For API details, see [UpdateLink](https://awscli.amazonaws.com/v2/documentation/api/latest/reference/networkmanager/update-link.html) in *AWS CLI Command Reference*.

## update-site

<a name="networkmanager_UpdateSite_cli_topic"></a>

The following code example shows how to use update-site.

AWS CLI
To update a site
The following update-site example updates the description for site site-444555aaabbb11223 in the specified global network.

```
aws networkmanager update-site \
    --global-network-id {{global-network-01231231231231231}} \
    --site-id {{site-444555aaabbb11223}} \
    --description {{"New York Office site"}}
```
Output:

```
{
    "Site": {
        "SiteId": "site-444555aaabbb11223",
        "SiteArn": "arn:aws:networkmanager::123456789012:site/global-network-01231231231231231/site-444555aaabbb11223",
        "GlobalNetworkId": "global-network-01231231231231231",
        "Description": "New York Office site",
        "Location": {
            "Latitude": "40.7128",
            "Longitude": "-74.0060"
        },
        "CreatedAt": 1575554528.0,
        "State": "UPDATING"
    }
}
```
For more information, see [Sites and links in AWS Global Networks for Transit Gateways](https://docs.aws.amazon.com/network-manager/latest/tgwnm/nm-sites.html) in the *Transit Gateway Network Manager Guide*.
+  For API details, see [UpdateSite](https://awscli.amazonaws.com/v2/documentation/api/latest/reference/networkmanager/update-site.html) in *AWS CLI Command Reference*.
