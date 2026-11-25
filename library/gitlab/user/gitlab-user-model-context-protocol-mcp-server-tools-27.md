---
title: "GitLab MCP server tools: get_artifact_file"
category: user
audience: agent
tags: ["gitlab"]
source_url: https://docs.gitlab.com/user/model_context_protocol/mcp_server_tools
last_reviewed: 2026-11-25
verified_against: "docs.gitlab.com latest (NOT pinned to 18.11.11-ee) 2026-11-25"
task: "Use GitLab MCP server tools: get_artifact_file."
relates_to:
  - by-subject/gitlab/user/gitlab-user-model-context-protocol-mcp-server-tools.md
  - by-subject/gitlab/user/gitlab-user-model-context-protocol-mcp-server-tools-26.md
  - by-subject/gitlab/user/gitlab-user-model-context-protocol-mcp-server-tools-28.md
---

# GitLab MCP server tools

> Source: https://docs.gitlab.com/user/model_context_protocol/mcp_server_tools · Verified against: docs.gitlab.com latest (NOT pinned to 18.11.11-ee) 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use GitLab MCP server tools: get_artifact_file.

## get_artifact_file

- [Introduced](https://gitlab.com/gitlab-org/gitlab/-/issues/585022) in GitLab 19.5.
- file_type parameter [introduced](https://gitlab.com/gitlab-org/gitlab/-/issues/632278) in GitLab 19.6.

This tool is part of the [ci](by-subject/gitlab/user/gitlab-user-model-context-protocol-mcp-server.md) toolset.

Reads a file from the artifacts of a CI/CD job as text: either a file inside the artifacts archive, or a
report artifact stored as its own file, such as a junit or sast report. To discover what a job or
pipeline produced, use the get_job or get_pipeline tool with include: artifacts.

| Parameter       | Type    | Required | Description |
|-----------------|---------|----------|-------------|
| url           | string  | No       | URL of the job. Provide this, or project_id and job_id. |
| project_id    | string  | No       | ID or full path of the project. Required if url is not provided. |
| job_id        | integer | No       | ID of the job. Required if url is not provided. |
| artifact_path | string  | No       | Path of the file inside the artifacts archive, for example coverage/index.html. Required when file_type is archive. |
| file_type     | string  | No       | Type of artifact to read. Default is archive. For a report stored as its own file, set the artifacts:reports type, for example junit or sast. artifact_path is then not needed. |
| byte_offset   | integer | No       | Byte offset to start reading the file from. Default is 0. |
| byte_limit    | integer | No       | Maximum number of bytes to return. Default and maximum is 1048576 (1 MB). |

Report artifacts from artifacts:reports are stored as separate files, not inside the archive. To read
one, set file_type to the report type. Compressed reports are decompressed before they are returned.

## get_artifact_file (cont. 1)

When the file is longer than byte_limit, the response reports the total size and tells you the
byte_offset to use for the next window. Binary files are not returned; the error names the file,
its size and type, and where to view it in the browser.

Examples:

- Read a test report from a job's artifacts:

  ```plaintext
  Read coverage/index.html from the artifacts of job 88 in project gitlab-org/gitlab
  ```

- Investigate a failed end-to-end test:

  ```plaintext
  Find the JUnit report in the artifacts of job 88 in gitlab-org/gitlab and summarize the failures
  ```

- Read a report artifact that is not in the archive:

  ```plaintext
  Read the sast report of job 88 in gitlab-org/gitlab
  ```
