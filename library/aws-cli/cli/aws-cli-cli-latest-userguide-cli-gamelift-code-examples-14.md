---
title: "Amazon GameLift Servers examples using AWS CLI: start-fleet-actions"
category: cli
audience: agent
tags: ["aws-cli"]
source_url: https://docs.aws.amazon.com/cli/latest/userguide/cli_gamelift_code_examples.md
last_reviewed: 2026-11-25
verified_against: "AWS CLI v2 user guide snapshot 2026-11-25"
task: "Use Amazon GameLift Servers examples using AWS CLI: start-fleet-actions."
relates_to:
  - by-subject/aws-cli/cli/aws-cli-cli-latest-userguide-cli-gamelift-code-examples.md
  - by-subject/aws-cli/cli/aws-cli-cli-latest-userguide-cli-gamelift-code-examples-13.md
  - by-subject/aws-cli/cli/aws-cli-cli-latest-userguide-cli-gamelift-code-examples-15.md
---

# Amazon GameLift Servers examples using AWS CLI

> Source: https://docs.aws.amazon.com/cli/latest/userguide/cli_gamelift_code_examples.md · Verified against: AWS CLI v2 user guide snapshot 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use Amazon GameLift Servers examples using AWS CLI: start-fleet-actions.

## start-fleet-actions

<a name="gamelift_StartFleetActions_cli_topic"></a>

The following code example shows how to use start-fleet-actions.

AWS CLI
To restart fleet automatic scaling activity
The following start-fleet-actions example resumes the use of all scaling policies that are defined for the specified fleet but were stopped by callingstop-fleet-actions. After starting, the scaling policies immediately begin tracking their respective metrics.

```
aws gamelift start-fleet-actions \
    --fleet-id {{fleet-a1b2c3d4-5678-90ab-cdef-EXAMPLE11111}} \
    --actions {{AUTO_SCALING}}
```
This command produces no output.
For more information, see [Auto-scale fleet capacity with Amazon GameLift Servers](https://docs.aws.amazon.com/gameliftservers/latest/developerguide/fleets-autoscaling.html) in the *Amazon GameLift Servers Developer Guide*.
+  For API details, see [StartFleetActions](https://awscli.amazonaws.com/v2/documentation/api/latest/reference/gamelift/start-fleet-actions.html) in *AWS CLI Command Reference*.

## stop-fleet-actions

<a name="gamelift_StopFleetActions_cli_topic"></a>

The following code example shows how to use stop-fleet-actions.

AWS CLI
To stop a fleet's automatic scaling activity
The following stop-fleet-actions example stops the use of all scaling policies that are defined for the specified fleet. After the policies are suspended, fleet capacity remains at the same active instance count unless you adjust it manually.

```
aws gamelift stop-fleet-actions \
    --fleet-id {{fleet-a1b2c3d4-5678-90ab-cdef-EXAMPLE11111}} \
    --actions {{AUTO_SCALING}}
```
This command produces no output.
For more information, see [Auto-scale fleet capacity with Amazon GameLift Servers](https://docs.aws.amazon.com/gameliftservers/latest/developerguide/fleets-autoscaling.html) in the *Amazon GameLift Servers Developer Guide*.
+  For API details, see [StopFleetActions](https://awscli.amazonaws.com/v2/documentation/api/latest/reference/gamelift/stop-fleet-actions.html) in *AWS CLI Command Reference*.

## update-build

<a name="gamelift_UpdateBuild_cli_topic"></a>

The following code example shows how to use update-build.

AWS CLI
To update a custom game build
The following update-build example changes the name and version information that is associated with a specified build resource. The returned build object verifies that the changes were made successfully.

```
aws gamelift update-build \
    --build-id {{build-a1b2c3d4-5678-90ab-cdef-EXAMPLE11111}} \
    --name {{MegaFrogRaceServer.NA.east}} \
    --build-version {{12345.east}}
```
Output:

```
{
    "Build": {
        "BuildArn": "arn:aws:gamelift:us-west-2::build/build-a1b2c3d4-5678-90ab-cdef-EXAMPLE11111",
        "BuildId": "build-a1b2c3d4-5678-90ab-cdef-EXAMPLE11111",
        "CreationTime": 1496708916.18,
        "Name": "MegaFrogRaceServer.NA.east",
        "OperatingSystem": "AMAZON_LINUX_2",
        "SizeOnDisk": 1304924,
        "Status": "READY",
        "Version": "12345.east"
    }
}
```
For more information, see [Update Your Build Files](https://docs.aws.amazon.com/gameliftservers/latest/developerguide/gamelift-build-cli-uploading-update-build-files.html) in the *Amazon GameLift Developer Guide*.
+  For API details, see [UpdateBuild](https://awscli.amazonaws.com/v2/documentation/api/latest/reference/gamelift/update-build.html) in *AWS CLI Command Reference*.
