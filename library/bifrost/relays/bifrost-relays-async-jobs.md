---
title: "Async Jobs"
category: relays
audience: agent
tags: ["bifrost"]
source_url: https://docs.getbifrost.ai/relays/async-jobs.md
last_reviewed: 2026-12-14
verified_against: "docs.getbifrost.ai snapshot 2026-12-14"
task: "Use Async Jobs."
relates_to:
  - by-subject/bifrost/relays/bifrost-relays-async-jobs-2.md
---

# Async Jobs

> Source: https://docs.getbifrost.ai/relays/async-jobs.md · Verified against: docs.getbifrost.ai snapshot 2026-12-14 · Last reviewed: 2026-12-14 · Task: Use Async Jobs.

> Charge an API that runs work in the background once per job, when it finishes, instead of on every status check.

Some APIs do not answer with the result. They start a job, hand back its id, and the caller asks for the status until the job is done. AWS Textract works this way: StartDocumentAnalysis returns a JobId, and GetDocumentAnalysis reports the status and, once it is done, the pages.

Priced as ordinary calls, such an API is charged on every status check, and the price of the work (the pages) is only known at the end. An async job on a route fixes both:

1. The call that starts the job is charged as usual, with the route's fee.
2. Bifrost reads the job id from the reply and checks the job itself, with the relay's credential, until it reports a final status.
3. When the job succeeds, Bifrost prices that final reply (for example, pages times a price per page) and charges it once to the budgets the start call was charged to.
4. The caller's own status checks cost nothing: Bifrost recognizes a call that matches the job's status check and relays it free, whatever route it reaches.

## Set up a job

> [tab] Web UI
>
> 1. Open Relays, select the relay and select Add Async Job above its routes.
> 2. Under Start Route, set the call that starts the job: method POST, path / and the header matcher X-Amz-Target = Textract.StartDocumentAnalysis. Set Fee per Start (USD) to 0.01 and Job ID Path to JobId.
> 3. Under Status Check, set how Bifrost checks the job: method POST, path /, the header X-Amz-Target = Textract.GetDocumentAnalysis, the body {"JobId":"{{job.id}}","MaxResults":1} with content type application/x-amz-json-1.1, Status Path JobStatus, Succeeded Statuses SUCCEEDED, PARTIAL_SUCCESS and Failed Statuses FAILED.
> 4. Under Job Pricing, set Price per Unit (USD) to 0.0015, Units Read From to the response, Measure to Number at path and Units Path to DocumentMetadata.Pages.
> 5. Select Add Async Job.
>
> The job shows in the routes table on its start route. Editing that route opens the async job again.

## Set up a job (cont. 1)

> [tab] config.json
>
> This Textract relay charges $0.01 to start an analysis and $0.0015 per page when it finishes. Status checks are free.
>
> ```json theme={null}
> {
>   "relays": [
>     {
>       "name": "textract",
>       "base_url": "https://textract.us-east-1.amazonaws.com",
>       "auth": { "type": "aws_sigv4", "aws": { "service": "textract" } },
>       "credential": { "aws": { "region": "us-east-1", "access_key": "env.AWS_ACCESS_KEY_ID", "secret_key": "env.AWS_SECRET_ACCESS_KEY" } },
>       "routes": [
>         {
>           "method": "POST",
>           "path": "/",
>           "headers": { "X-Amz-Target": "Textract.StartDocumentAnalysis" },
>           "usage": { "cost_per_request": 0.01 },
>           "job": {
>             "id_path": "JobId",
>             "poll": {
>               "method": "POST",
>               "path": "/",
>               "headers": { "X-Amz-Target": "Textract.GetDocumentAnalysis" },
> "body": "{\"JobId\":\"{{job.id}}\",\"MaxResults\":1}",
>               "content_type": "application/x-amz-json-1.1"
>             },
>             "status_path": "JobStatus",
>             "succeeded": ["SUCCEEDED", "PARTIAL_SUCCESS"],
>             "failed": ["FAILED"],
>             "interval_seconds": 30,
>             "timeout_seconds": 21600,
>             "usage": { "units_path": "DocumentMetadata.Pages", "cost_per_unit": 0.0015 }
>           }
>         }
>       ]
>     }
>   ]
> }
> ```
