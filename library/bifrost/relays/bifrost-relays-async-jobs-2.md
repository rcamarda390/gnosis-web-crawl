---
title: "Async Jobs: Set up a job (cont. 2)"
category: relays
audience: agent
tags: ["bifrost"]
source_url: https://docs.getbifrost.ai/relays/async-jobs.md
last_reviewed: 2026-12-14
verified_against: "docs.getbifrost.ai snapshot 2026-12-14"
task: "Use Async Jobs: Set up a job (cont. 2)."
relates_to:
  - by-subject/bifrost/relays/bifrost-relays-async-jobs.md
  - by-subject/bifrost/relays/bifrost-relays-async-jobs-3.md
---

# Async Jobs

> Source: https://docs.getbifrost.ai/relays/async-jobs.md · Verified against: docs.getbifrost.ai snapshot 2026-12-14 · Last reviewed: 2026-12-14 · Task: Use Async Jobs: Set up a job (cont. 2).

## Set up a job (cont. 2)

> [tab] Helm
>
> The same relay under bifrost.relays:
>
> ```yaml theme={null}
> bifrost:
>   relays:
>     - name: textract
>       base_url: "https://textract.us-east-1.amazonaws.com"
>       auth:
>         type: aws_sigv4
>         aws:
>           service: textract
>       credential:
>         aws:
>           region: us-east-1
>           access_key: "env.AWS_ACCESS_KEY_ID"
>           secret_key: "env.AWS_SECRET_ACCESS_KEY"
>       routes:
>         - method: POST
>           path: /
>           headers:
>             X-Amz-Target: "Textract.StartDocumentAnalysis"
>           usage:
>             cost_per_request: 0.01
>           job:
>             id_path: JobId
>             poll:
>               method: POST
>               path: /
>               headers:
>                 X-Amz-Target: Textract.GetDocumentAnalysis
> body: '{"JobId":"{{job.id}}","MaxResults":1}'
>               content_type: application/x-amz-json-1.1
>             status_path: JobStatus
>             succeeded: [SUCCEEDED, PARTIAL_SUCCESS]
>             failed: [FAILED]
>             interval_seconds: 30
>             timeout_seconds: 21600
>             usage:
>               units_path: DocumentMetadata.Pages
>               cost_per_unit: 0.0015
> ```

MaxResults: 1 keeps each check small: Textract still reports JobStatus and DocumentMetadata.Pages, without the full results.

The start route names one operation because each start has its own status call: StartDocumentAnalysis is checked with GetDocumentAnalysis, while StartDocumentTextDetection needs GetDocumentTextDetection. To charge text detection jobs too, add a second start route for Textract.StartDocumentTextDetection with its own job.poll.

## Fields

| Field | Required | What it does |
| - | - | - |
| id_path | Yes | Where the job id is in the start call's reply, such as JobId. |
| poll.method | No | Method of the status check. Default POST. |
| poll.path | Yes | Path of the status check below the base URL. {{job.id}} is replaced with the job id, as in /jobs/{{job.id}}. {{job.id}} must appear in the path, a header or the body. A query parameter that carries a credential is refused. |
| poll.headers | No | Headers of the status check. Values may contain {{job.id}}. Headers that carry a credential are refused: the relay adds its own. |
| poll.body | No | Body of the status check. {{job.id}} is replaced, escaped for the body's type: JSON, form-encoded or XML. |
| poll.content_type | No | Content type of the body. Default application/json. |
| status_path | Yes | Where the status is in the status check's reply, such as JobStatus. |
| succeeded | Yes | Statuses that end the job and charge it. Letter case is ignored. |
| failed | No | Statuses that end the job without a charge. |
| interval_seconds | No | Seconds between checks. Default 30, and shorter than the timeout (the default counts). The first check is due one interval after the start; with a timeout close to the interval it can run just after the deadline, where it still counts as the job's last check. Bifrost looks for due jobs every 10 seconds, and checks less often after many attempts. |
| timeout_seconds | No | Stop checking after this long. Default 3600, at most 7 days. The job is checked once more at the deadline. |
| reused_id_is_new_job | No | true when the API can hand back an id it already used for new work, such as a job id the caller picks. Then a start that returns the id of a job already charged starts a new job. Default false: such a start is a retry and is not charged again. |

## Fields (cont. 1)

| Field | Required | What it does |
| - | - | - |
| usage | No | How the final reply is priced, over the route's and the relay's [pricing](by-subject/bifrost/relays/bifrost-relays-pricing.md). Only a cost_per_request set here is charged again: the route's fee was charged when the job started. |

A route that starts a job must be billable and is never streamed, because Bifrost reads the job id from its reply.
