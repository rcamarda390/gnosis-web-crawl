---
title: "AWS IoT Jobs SDK release examples using AWS CLI: start-next-pending-job-execution"
category: cli
audience: agent
tags: ["aws-cli"]
source_url: https://docs.aws.amazon.com/cli/latest/userguide/cli_iot-jobs-data-plane_code_examples.md
last_reviewed: 2026-11-25
verified_against: "AWS CLI v2 user guide snapshot 2026-11-25"
task: "Use AWS IoT Jobs SDK release examples using AWS CLI: start-next-pending-job-execution."
relates_to:
  - by-subject/aws-cli/cli/aws-cli-cli-latest-userguide-cli-iot-jobs-data-plane-code-examples.md
---

# AWS IoT Jobs SDK release examples using AWS CLI

> Source: https://docs.aws.amazon.com/cli/latest/userguide/cli_iot-jobs-data-plane_code_examples.md · Verified against: AWS CLI v2 user guide snapshot 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use AWS IoT Jobs SDK release examples using AWS CLI: start-next-pending-job-execution.

## start-next-pending-job-execution

<a name="iot-jobs-data-plane_StartNextPendingJobExecution_cli_topic"></a>

The following code example shows how to use start-next-pending-job-execution.

AWS CLI
To get and start the next pending job execution for a thing
The following start-next-pending-job-execution example retrieves and starts the next job execution whose status is IN\_PROGRESS or QUEUED for the specified thing.

```
aws iot-jobs-data start-next-pending-job-execution \
    --thing-name {{MotionSensor1}} \
    --endpoint-url {{https://1234567890abcd.jobs.iot.us-west-2.amazonaws.com}}
```
Output:

```
{
    "execution": {
        "approximateSecondsBeforeTimedOut": 88,
        "executionNumber": 2939653338,
        "jobId": "SampleJob",
        "lastUpdatedAt": 1567714853,
        "queuedAt": 1567701902,
        "startedAt": 1567714871,
        "status": "IN_PROGRESS",
        "thingName": "MotionSensor1 ",
        "versionNumber": 3
    }
}
```
For more information, see [Devices and Jobs](https://docs.aws.amazon.com/iot/latest/developerguide/jobs-devices.html) in the *AWS IoT Developer Guide*.
+  For API details, see [StartNextPendingJobExecution](https://awscli.amazonaws.com/v2/documentation/api/latest/reference/iot-jobs-data/start-next-pending-job-execution.html) in *AWS CLI Command Reference*.

## update-job-execution

<a name="iot-jobs-data-plane_UpdateJobExecution_cli_topic"></a>

The following code example shows how to use update-job-execution.

AWS CLI
To update the status of a job execution
The following update-job-execution example updates the status of the specified job and thing.

```
aws iot-jobs-data update-job-execution \
    --job-id {{SampleJob}} \
    --thing-name {{MotionSensor1}} \
    --status {{REMOVED}} \
    --endpoint-url {{https://1234567890abcd.jobs.iot.us-west-2.amazonaws.com}}
```
Output:

```
{
    "executionState": {
        "status": "REMOVED",
        "versionNumber": 3
    }
}
```
For more information, see [Devices and Jobs](https://docs.aws.amazon.com/iot/latest/developerguide/jobs-devices.html) in the *AWS IoT Developer Guide*.
+  For API details, see [UpdateJobExecution](https://awscli.amazonaws.com/v2/documentation/api/latest/reference/iot-jobs-data/update-job-execution.html) in *AWS CLI Command Reference*.
