---
title: "MediaTailor examples using AWS CLI"
category: cli
audience: agent
tags: ["aws-cli"]
source_url: https://docs.aws.amazon.com/cli/latest/userguide/cli_mediatailor_code_examples.md
last_reviewed: 2026-11-25
verified_against: "AWS CLI v2 user guide snapshot 2026-11-25"
task: "Use MediaTailor examples using AWS CLI."
relates_to:
  - by-subject/aws-cli/cli/aws-cli-cli-latest-userguide-cli-mediatailor-code-examples-2.md
---

# MediaTailor examples using AWS CLI

> Source: https://docs.aws.amazon.com/cli/latest/userguide/cli_mediatailor_code_examples.md · Verified against: AWS CLI v2 user guide snapshot 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use MediaTailor examples using AWS CLI.

The following code examples show you how to perform actions and implement common scenarios by using the AWS Command Line Interface with MediaTailor.

*Actions* are code excerpts from larger programs and must be run in context. While actions show you how to call individual service functions, you can see actions in context in their related scenarios.

Each example includes a link to the complete source code, where you can find instructions on how to set up and run the code in context.

Topics
+ Actions

## Actions

<a name="actions"></a>

## delete-playback-configuration

<a name="mediatailor_DeletePlaybackConfiguration_cli_topic"></a>

The following code example shows how to use delete-playback-configuration.

AWS CLI
To delete a configuration
The following delete-playback-configuration example deletes a configuration named campaign_short.

```
aws mediatailor delete-playback-configuration \
    --name {{campaign_short}}
```
This command produces no output.
For more information, see [Deleting a Configuration](https://docs.aws.amazon.com/mediatailor/latest/ug/configurations-delete.html) in the *AWS Elemental MediaTailor User Guide*.
+  For API details, see [DeletePlaybackConfiguration](https://awscli.amazonaws.com/v2/documentation/api/latest/reference/mediatailor/delete-playback-configuration.html) in *AWS CLI Command Reference*.

## get-playback-configuration

<a name="mediatailor_GetPlaybackConfiguration_cli_topic"></a>

The following code example shows how to use get-playback-configuration.

AWS CLI
To describe a configuration
The following get-playback-configuration example displays all of the details of the configuration named west_campaign.

```
aws mediatailor get-playback-configuration \
    --name {{west_campaign}}
```
Output:

```
{
    "AdDecisionServerUrl": "http://your.ads.url",
    "CdnConfiguration": {},
    "DashConfiguration": {
        "ManifestEndpointPrefix": "https://170c14299689462897d0cc45fc2000bb.mediatailor.us-west-2.amazonaws.com/v1/dash/1cbfeaaecb69778e0c167d0505a2bc57da2b1754/west_campaign/",
        "MpdLocation": "EMT_DEFAULT",
        "OriginManifestType": "MULTI_PERIOD"
    },
    "HlsConfiguration": {
        "ManifestEndpointPrefix": "https://170c14299689462897d0cc45fc2000bb.mediatailor.us-west-2.amazonaws.com/v1/master/1cbfeaaecb69778e0c167d0505a2bc57da2b1754/west_campaign/"
    },
    "Name": "west_campaign",
    "PlaybackConfigurationArn": "arn:aws:mediatailor:us-west-2:123456789012:playbackConfiguration/west_campaign",
    "PlaybackEndpointPrefix": "https://170c14299689462897d0cc45fc2000bb.mediatailor.us-west-2.amazonaws.com",
    "SessionInitializationEndpointPrefix": "https://170c14299689462897d0cc45fc2000bb.mediatailor.us-west-2.amazonaws.com/v1/session/1cbfeaaecb69778e0c167d0505a2bc57da2b1754/west_campaign/",
    "Tags": {},
    "VideoContentSourceUrl": "https://8343f7014c0ea438.mediapackage.us-west-2.amazonaws.com/out/v1/683f0f2ff7cd43a48902e6dcd5e16dcf/index.m3u8"
}
```
For more information, see [Viewing a Configuration](https://docs.aws.amazon.com/mediatailor/latest/ug/configurations-view.html) in the *AWS Elemental MediaTailor User Guide*.
+  For API details, see [GetPlaybackConfiguration](https://awscli.amazonaws.com/v2/documentation/api/latest/reference/mediatailor/get-playback-configuration.html) in *AWS CLI Command Reference*.

## list-playback-configurations

<a name="mediatailor_ListPlaybackConfigurations_cli_topic"></a>

The following code example shows how to use list-playback-configurations.

AWS CLI
To list all configurations
The following list-playback-configurations example displays all of the details of the configuration on the current AWS account.

```
aws mediatailor list-playback-configurations
```
Output:
