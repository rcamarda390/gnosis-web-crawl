---
title: "BytePlus: 6. Video Generation"
category: providers
audience: agent
tags: ["bifrost"]
source_url: https://docs.getbifrost.ai/providers/supported-providers/byteplus.md
last_reviewed: 2026-12-14
verified_against: "docs.getbifrost.ai snapshot 2026-12-14"
task: "Use BytePlus: 6. Video Generation."
relates_to:
  - by-subject/bifrost/providers/bifrost-providers-supported-providers-byteplus.md
  - by-subject/bifrost/providers/bifrost-providers-supported-providers-byteplus-3.md
---

# BytePlus

> Source: https://docs.getbifrost.ai/providers/supported-providers/byteplus.md · Verified against: docs.getbifrost.ai snapshot 2026-12-14 · Last reviewed: 2026-12-14 · Task: Use BytePlus: 6. Video Generation.

## 6. Video Generation

Seedance video generation is asynchronous. Create a task, poll it, then download the result.

```bash theme={null}
curl -X POST http://localhost:8080/v1/videos \
  -H "Content-Type: application/json" \
  -d '{
    "model": "byteplus/dreamina-seedance-2-5-260628",
    "prompt": "A paper boat drifting down a rainy street",
    "seconds": "5",
    "size": "1280x720"
  }'
```

| Operation | Endpoint | Notes |
| - | - | - |
| Create | POST /v1/videos | Returns a queued job ID |
| Get status | GET /v1/videos/{id} | Poll until status: completed. Ark keeps task records for 7 days. |
| List | GET /v1/videos | limit sets the page size. Ark pages by number, so an after cursor is rejected with a 400. |
| Download content | GET /v1/videos/{id}/content | Fetches the MP4 from the task's signed URL, which expires after 24 hours |
| Cancel or delete | DELETE /v1/videos/{id} | Cancels a queued task or deletes a finished one's record |

## Parameter mapping

| Bifrost parameter | Ark field | Notes |
| - | - | - |
| prompt | content[] text item | Required |
| input_reference | content[] image item with role first_frame | Image to video |
| video_uri | content[] video item with role reference_video | Models that accept reference video only |
| output_format | output_format | mp4 (default) or mov. Seedance 2.5 only. |
| seconds | duration | Rounded to whole seconds |
| size | resolution + ratio | The short side picks 480p, 720p or 1080p, and the shape picks the closest ratio |
| seed | seed | |
| audio | generate_audio | Models with audio output only |
| extra_params.resolution, extra_params.ratio | resolution, ratio | Override the values derived from size. ratio also accepts adaptive. |
| extra_params.last_frame | content[] image item with role last_frame | |
| extra_params.reference_images | content[] image items with role reference_image | Can't be combined with first or last frame images |
| extra_params.reference_videos | content[] video items with role reference_video | Added after video_uri. Seedance 2.5 takes up to 10, Seedance 2.0 up to 3. |
| extra_params.reference_audios | content[] audio items with role reference_audio | wav or mp3. Seedance 2.5 and 2.0 only. |
| extra_params.draft_task_id | content[] draft task item | Turns a draft into the final video. prompt is optional when it is set. |
| extra_params.callback_url | callback_url | |

Image references, and the first and last frames, also accept the asset://<ASSET_ID> form for media in your Ark asset library.

## Parameter mapping (cont. 1)

Other extra params are sent to Ark unchanged. That covers draft, return_last_frame, service_tier, priority, execution_expires_after, omni_reference_task_type, camera_fixed, frames, watermark and safety_identifier. A task created with return_last_frame: true lists the final frame as a second videos[] entry with content_type: image/jpeg, after the video, so GET /v1/videos/{id}/content still downloads the video. A mov output comes back with content_type: video/quicktime.

To work from a draft, create a task with draft: true at 480p, then create a second task with extra_params.draft_task_id set to the draft's ID as Bifrost returned it. Drafts are valid for 7 days.

Failed, cancelled and expired tasks all come back as status: failed, with Ark's error code when it gives one. Model availability differs by region, so check the ModelArk console before pointing video traffic at a non-default region.
