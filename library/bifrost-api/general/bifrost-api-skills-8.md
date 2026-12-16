---
title: "Skills: GET /api/skills/{id}/versions: responses"
category: general
audience: agent
tags: ["bifrost-api"]
source_url: https://docs.getbifrost.ai/openapi/openapi-oss.json#skills
last_reviewed: 2026-12-16
verified_against: "bifrost openapi-oss 1.0.0 2026-12-16"
task: "Use Skills: GET /api/skills/{id}/versions: responses."
relates_to:
  - by-subject/bifrost-api/general/bifrost-api-skills.md
  - by-subject/bifrost-api/general/bifrost-api-skills-7.md
---

# Skills

> Source: https://docs.getbifrost.ai/openapi/openapi-oss.json#skills · Verified against: bifrost openapi-oss 1.0.0 2026-12-16 · Last reviewed: 2026-12-16 · Task: Use Skills: GET /api/skills/{id}/versions: responses.

## GET /api/skills/{id}/versions: responses

Response 200: Successful response

Content type: application/json. Schema: ListSkillVersionsResponse

- versions: array of SkillVersion
  - id: string
  - skill_id: string
  - version: string
  - skill_md_body: string. SKILL.md body for this version. Included when a full version is loaded.
  - frontmatter_snapshot: object. Frontmatter snapshot for this version.
  - created_by: string, nullable
  - created_at: string (date-time)
  - files: array of SkillFile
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
- total: integer (int64)
- limit: integer
- offset: integer

Response 404: Resource not found. Schema: BifrostError

Response 500: Internal server error. Schema: BifrostError
