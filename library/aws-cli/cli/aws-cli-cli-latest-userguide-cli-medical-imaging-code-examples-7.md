---
title: "HealthImaging examples using AWS CLI: list-tags-for-resource"
category: cli
audience: agent
tags: ["aws-cli"]
source_url: https://docs.aws.amazon.com/cli/latest/userguide/cli_medical-imaging_code_examples.md
last_reviewed: 2026-11-25
verified_against: "AWS CLI v2 user guide snapshot 2026-11-25"
task: "Use HealthImaging examples using AWS CLI: list-tags-for-resource."
relates_to:
  - by-subject/aws-cli/cli/aws-cli-cli-latest-userguide-cli-medical-imaging-code-examples.md
  - by-subject/aws-cli/cli/aws-cli-cli-latest-userguide-cli-medical-imaging-code-examples-6.md
  - by-subject/aws-cli/cli/aws-cli-cli-latest-userguide-cli-medical-imaging-code-examples-8.md
---

# HealthImaging examples using AWS CLI

> Source: https://docs.aws.amazon.com/cli/latest/userguide/cli_medical-imaging_code_examples.md · Verified against: AWS CLI v2 user guide snapshot 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use HealthImaging examples using AWS CLI: list-tags-for-resource.

## list-tags-for-resource

<a name="medical-imaging_ListTagsForResource_cli_topic"></a>

The following code example shows how to use list-tags-for-resource.

AWS CLI
Example 1: To list resource tags for a data store
The following list-tags-for-resource example lists tags for a data store.

```
aws medical-imaging list-tags-for-resource \
    --resource-arn {{"arn:aws:medical-imaging:us-west-2:123456789012:datastore/12345678901234567890123456789012"}}
```
Output:

```
{
    "tags":{
        "Deployment":"Development"
    }
}
```
Example 2: To list resource tags for an image set
The following list-tags-for-resource example lists tags for an image set.

```
aws medical-imaging list-tags-for-resource \
    --resource-arn {{"arn:aws:medical-imaging:us-west-2:123456789012:datastore/12345678901234567890123456789012/imageset/18f88ac7870584f58d56256646b4d92b"}}
```
Output:

```
{
    "tags":{
        "Deployment":"Development"
    }
}
```
For more information, see [Tagging resources with AWS HealthImaging](https://docs.aws.amazon.com/healthimaging/latest/devguide/tagging.html) in the *AWS HealthImaging Developer Guide*.
+  For API details, see [ListTagsForResource](https://awscli.amazonaws.com/v2/documentation/api/latest/reference/medical-imaging/list-tags-for-resource.html) in *AWS CLI Command Reference*.

## search-image-sets

<a name="medical-imaging_SearchImageSets_cli_topic"></a>

The following code example shows how to use search-image-sets.

AWS CLI
Example 1: To search image sets with an EQUAL operator
The following search-image-sets example uses the EQUAL operator to search image sets based on a specific value.

```
aws medical-imaging search-image-sets \
    --datastore-id {{12345678901234567890123456789012}} \
    --search-criteria {{file://search-criteria.json}}
```
Contents of search-criteria.json:

```
{
    "filters": [{
        "values": [{"DICOMPatientId" : "SUBJECT08701"}],
        "operator": "EQUAL"
    }]
}
```
Output:

```
{
    "imageSetsMetadataSummaries": [{
        "imageSetId": "09876543210987654321098765432109",
        "createdAt": "2022-12-06T21:40:59.429000+00:00",
        "version": 1,
        "DICOMTags": {
            "DICOMStudyId": "2011201407",
            "DICOMStudyDate": "19991122",
            "DICOMPatientSex": "F",
            "DICOMStudyInstanceUID": "1.2.840.99999999.84710745.943275268089",
            "DICOMPatientBirthDate": "19201120",
            "DICOMStudyDescription": "UNKNOWN",
            "DICOMPatientId": "SUBJECT08701",
            "DICOMPatientName": "Melissa844 Huel628",
            "DICOMNumberOfStudyRelatedInstances": 1,
            "DICOMStudyTime": "140728",
            "DICOMNumberOfStudyRelatedSeries": 1
        },
        "updatedAt": "2022-12-06T21:40:59.429000+00:00"
    }]
}
```
Example 2: To search image sets with a BETWEEN operator using DICOMStudyDate and DICOMStudyTime
The following search-image-sets example searches for image sets with DICOM Studies generated between January 1, 1990 (12:00 AM) and January 1, 2023 (12:00 AM).
Note: DICOMStudyTime is optional. If it is not present, 12:00 AM (start of the day) is the time value for the dates provided for filtering.
