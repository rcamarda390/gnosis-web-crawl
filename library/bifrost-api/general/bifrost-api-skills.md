---
title: "Skills"
category: general
audience: agent
tags: ["bifrost-api"]
source_url: https://docs.getbifrost.ai/openapi/openapi-oss.json#skills
last_reviewed: 2026-12-16
verified_against: "bifrost openapi-oss 1.0.0 2026-12-16"
task: "Use Skills."
relates_to:
  - by-subject/bifrost-api/general/bifrost-api-skills-2.md
---

# Skills

> Source: https://docs.getbifrost.ai/openapi/openapi-oss.json#skills · Verified against: bifrost openapi-oss 1.0.0 2026-12-16 · Last reviewed: 2026-12-16 · Task: Use Skills.

Skills Repository management, marketplace, and download endpoints

Operations: 16.

## GET /api/skills

List skills

Returns a paginated list of skills from the Skills Repository.

Operation ID: listSkills. Auth: ManagementBearerAuth or BasicAuth.

## GET /api/skills: parameters

| Name | In | Required | Type | Description |
|---|---|---|---|---|
| search | query | no | string | Search by skill name or description. |
| sort_by | query | no | string | Field to sort by. One of: name, updated_at, created_at Default: "created_at" |
| order | query | no | string | Sort order. One of: asc, desc Default: "desc" |
| limit | query | no | integer | Number of skills to return. Maximum 100. Default: 50 |
| offset | query | no | integer | Number of skills to skip. Default: 0 |

## GET /api/skills: responses

Response 200: Successful response

Content type: application/json. Schema: ListSkillsResponse

## GET /api/skills: responses (cont. 1)

- skills: array of Skill
  - id: string
  - name: string
  - description: string
  - license: string, nullable
  - compatibility: string, nullable
  - metadata: object, map of string to string. Metadata emitted under the metadata frontmatter key.
  - extra_frontmatter: object. Additional top-level SKILL.md frontmatter fields.
  - allowed_tools: string, nullable. Tool guidance emitted in SKILL.md frontmatter.
  - skill_md_body: string. Markdown body of the composed SKILL.md.
  - latest_version: string. Currently served version.
  - created_by: string, nullable
  - created_at: string (date-time)
  - updated_at: string (date-time)
  - files: array of SkillFile. Files attached to the currently served version.
    - path: string, required. Relative file path inside the skill package.
    - source_type: SkillSourceType, required. Source backing for an attached skill file.. One of: url, dataurl, text, upload
    - content: string. Inline file content for text source files.
    - source_url: string (uri). HTTP or HTTPS URL for url source files.
    - dataurl: string. Data URL payload for dataurl source files.
    - upload_id: string. Upload identifier returned by the multipart upload endpoint.
    - storage_key: string. Object-storage key for an uploaded or stored file.
    - blob_id: string. Database blob ID used when object storage is not configured.
    - mime_type: string. MIME type for the file. Optional; for url sources it is inferred from the URL and any supplied value is replaced.
    - id: string. File row ID.
    - skill_version_id: string. Version snapshot ID this file belongs to.
    - file_size_bytes: integer (int64). File size in bytes when known.
    - created_at: string (date-time)
    - updated_at: string (date-time)
  - file_count: integer (int64). Number of files in the currently served version.
  - highest_version: string. Highest created SemVer for validation, even if an older version is served.
- total: integer (int64)
- limit: integer

## GET /api/skills: responses (cont. 2)

- offset: integer

Response 500: Internal server error. Schema: BifrostError

## POST /api/skills

Create skill

Creates a new skill and immediately serves its first immutable version.

Operation ID: createSkill. Auth: ManagementBearerAuth or BasicAuth.
