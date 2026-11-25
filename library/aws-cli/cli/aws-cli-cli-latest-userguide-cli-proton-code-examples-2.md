---
title: "AWS Proton examples using AWS CLI: create-service"
category: cli
audience: agent
tags: ["aws-cli"]
source_url: https://docs.aws.amazon.com/cli/latest/userguide/cli_proton_code_examples.md
last_reviewed: 2026-11-25
verified_against: "AWS CLI v2 user guide snapshot 2026-11-25"
task: "Use AWS Proton examples using AWS CLI: create-service."
relates_to:
  - by-subject/aws-cli/cli/aws-cli-cli-latest-userguide-cli-proton-code-examples.md
  - by-subject/aws-cli/cli/aws-cli-cli-latest-userguide-cli-proton-code-examples-3.md
---

# AWS Proton examples using AWS CLI

> Source: https://docs.aws.amazon.com/cli/latest/userguide/cli_proton_code_examples.md · Verified against: AWS CLI v2 user guide snapshot 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use AWS Proton examples using AWS CLI: create-service.

## create-service

<a name="proton_CreateService_cli_topic"></a>

The following code example shows how to use create-service.

AWS CLI
To create a service
The following create-service example creates a service with a service pipeline.

```
aws proton create-service \
    --name {{"MySimpleService"}} \
    --template-name {{"fargate-service"}} \
    --template-major-version {{"1"}} \
    --branch-name {{"mainline"}} \
    --repository-connection-arn {{"arn:aws:codestar-connections:region-id:account-id:connection/a1b2c3d4-5678-90ab-cdef-EXAMPLE11111"}} \
    --repository-id {{"myorg/myapp"}} \
    --spec {{file://spec.yaml}}
```
Contents of spec.yaml:

```
proton: ServiceSpec

pipeline:
    my_sample_pipeline_required_input: "hello"
    my_sample_pipeline_optional_input: "bye"

instances:
    - name: "acme-network-dev"
        environment: "ENV_NAME"
        spec:
            my_sample_service_instance_required_input: "hi"
            my_sample_service_instance_optional_input: "ho"
```
Output:

```
{
    "service": {
        "arn": "arn:aws:proton:region-id:123456789012:service/MySimpleService",
        "createdAt": "2020-11-18T19:50:27.460000+00:00",
        "lastModifiedAt": "2020-11-18T19:50:27.460000+00:00",
        "name": "MySimpleService",
        "repositoryConnectionArn": "arn:aws:codestar-connections:region-id:123456789012connection/a1b2c3d4-5678-90ab-cdef-EXAMPLE11111",
        "repositoryId": "myorg/myapp",
        "status": "CREATE_IN_PROGRESS",
        "templateName": "fargate-service"
    }
}
```
For more information, see [Create a service](https://docs.aws.amazon.com/proton/latest/adminguide/ag-create-svc.html) in the *The AWS Proton Administrator Guide* and [Create a service](https://docs.aws.amazon.com/proton/latest/userguide/ug-svc-create.html) in the *The AWS Proton User Guide*.
+  For API details, see [CreateService](https://awscli.amazonaws.com/v2/documentation/api/latest/reference/proton/create-service.html) in *AWS CLI Command Reference*.

## delete-service

<a name="proton_DeleteService_cli_topic"></a>

The following code example shows how to use delete-service.

AWS CLI
To delete a service
The following delete-service example deletes a service.

```
aws proton delete-service \
    --name {{"simple-svc"}}
```
Output:

```
{
    "service": {
        "arn": "arn:aws:proton:region-id:123456789012:service/simple-svc",
        "branchName": "mainline",
        "createdAt": "2020-11-28T22:40:50.512000+00:00",
        "description": "Edit by updating description",
        "lastModifiedAt": "2020-11-29T00:30:39.248000+00:00",
        "name": "simple-svc",
        "repositoryConnectionArn": "arn:aws:codestar-connections:region-id:123456789012:connection/a1b2c3d4-5678-90ab-cdef-EXAMPLE11111",
        "repositoryId": "myorg/myapp",
        "status": "DELETE_IN_PROGRESS",
        "templateName": "fargate-service"
    }
}
```
For more information, see [Delete a service](https://docs.aws.amazon.com/proton/latest/adminguide/ag-svc-delete.html) in the *The AWS Proton Administrator Guide*.
+  For API details, see [DeleteService](https://awscli.amazonaws.com/v2/documentation/api/latest/reference/proton/delete-service.html) in *AWS CLI Command Reference*.
