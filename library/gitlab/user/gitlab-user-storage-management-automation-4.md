---
title: "Automate storage management: Manage CI/CD pipeline storage"
category: user
audience: agent
tags: ["gitlab"]
source_url: https://docs.gitlab.com/user/storage_management_automation
last_reviewed: 2026-11-25
verified_against: "docs.gitlab.com latest (NOT pinned to 18.11.11-ee) 2026-11-25"
task: "Use Automate storage management: Manage CI/CD pipeline storage."
relates_to:
  - by-subject/gitlab/user/gitlab-user-storage-management-automation.md
  - by-subject/gitlab/user/gitlab-user-storage-management-automation-3.md
  - by-subject/gitlab/user/gitlab-user-storage-management-automation-5.md
---

# Automate storage management

> Source: https://docs.gitlab.com/user/storage_management_automation · Verified against: docs.gitlab.com latest (NOT pinned to 18.11.11-ee) 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use Automate storage management: Manage CI/CD pipeline storage.

## Manage CI/CD pipeline storage

Job artifacts consume most of the pipeline storage, and job logs can also generate several hundreds of kilobytes.
You should delete the unnecessary job artifacts first and then clean up job logs after analysis.

> [!warning]
> Deleting job log and artifacts is a destructive action that cannot be reverted. Use with caution. Deleting certain files, including report artifacts, job logs, and metadata files, affects GitLab features that use these files as data sources.

## List job artifacts

To analyze pipeline storage, you can use the [Job API endpoint](https://docs.gitlab.com/api/jobs.md#list-all-jobs-for-a-project) to retrieve a list of
job artifacts. The endpoint returns the job artifacts file_type key in the artifacts attribute.
The file_type key indicates the artifact type:

- archive is used for the generated job artifacts as a zip file.
- metadata is used for additional metadata in a Gzip file.
- trace is used for the job.log as a raw file.

Job artifacts provide a data structure that can be written as a cache file to
disk, which you can use to test the implementation.

Based on the example code for fetching all projects, you can extend the Python script to do more analysis.

The following example shows a response from a query for job artifacts in a project:

```json
[
    {
        "file_type": "archive",
        "size": 1049089,
        "filename": "artifacts.zip",
        "file_format": "zip"
    },
    {
        "file_type": "metadata",
        "size": 157,
        "filename": "metadata.gz",
        "file_format": "gzip"
    },
    {
        "file_type": "trace",
        "size": 3146,
        "filename": "job.log",
        "file_format": null
    }
]
```

Based on how you implement the script, you could either:

- Collect all job artifacts and print a summary table at the end of the script.
- Print the information immediately.

In the following example, job artifacts are collected in the ci_job_artifacts list. The script
loops over all projects, and fetches:

- The project_obj object variable that contains all attributes.
- The artifacts attribute from the job object.

You can use [keyset pagination](https://python-gitlab.readthedocs.io/en/stable/api-usage.html#pagination)
to iterate over large lists of pipelines and jobs.
