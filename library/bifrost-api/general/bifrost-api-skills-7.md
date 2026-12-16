---
title: "Skills: POST /api/skills/{id}/shift-version: responses (cont. 1)"
category: general
audience: agent
tags: ["bifrost-api"]
source_url: https://docs.getbifrost.ai/openapi/openapi-oss.json#skills
last_reviewed: 2026-12-16
verified_against: "bifrost openapi-oss 1.0.0 2026-12-16"
task: "Use Skills: POST /api/skills/{id}/shift-version: responses (cont. 1)."
relates_to:
  - by-subject/bifrost-api/general/bifrost-api-skills.md
  - by-subject/bifrost-api/general/bifrost-api-skills-6.md
  - by-subject/bifrost-api/general/bifrost-api-skills-8.md
---

# Skills

> Source: https://docs.getbifrost.ai/openapi/openapi-oss.json#skills · Verified against: bifrost openapi-oss 1.0.0 2026-12-16 · Last reviewed: 2026-12-16 · Task: Use Skills: POST /api/skills/{id}/shift-version: responses (cont. 1).

## POST /api/skills/{id}/shift-version: responses (cont. 1)

- skill: Skill. Skill repository entry and currently served version metadata.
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

## POST /api/skills/{id}/shift-version: responses (cont. 2)

Response 400: Bad request. Schema: BifrostError

Response 404: Resource not found. Schema: BifrostError

Response 500: Internal server error. Schema: BifrostError

## GET /api/skills/{id}/versions

List skill versions

Returns immutable version snapshots for a skill.

Operation ID: listSkillVersions. Auth: ManagementBearerAuth or BasicAuth.

## GET /api/skills/{id}/versions: parameters

| Name | In | Required | Type | Description |
|---|---|---|---|---|
| id | path | yes | string | Skill ID |
| search | query | no | string | Search versions by version string. |
| sort_by | query | no | string | Field to sort by. One of: version, created_at Default: "created_at" |
| order | query | no | string | Sort order. One of: asc, desc Default: "desc" |
| limit | query | no | integer | Number of versions to return. Maximum 100. Default: 25 |
| offset | query | no | integer | Number of versions to skip. Default: 0 |
