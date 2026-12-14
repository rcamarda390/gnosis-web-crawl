---
title: "Decisions: Request"
category: quickstart
audience: agent
tags: ["bifrost"]
source_url: https://docs.getbifrost.ai/quickstart/go-sdk/decisions.md
last_reviewed: 2026-12-14
verified_against: "docs.getbifrost.ai snapshot 2026-12-14"
task: "Use Decisions: Request."
relates_to:
  - by-subject/bifrost/quickstart/bifrost-quickstart-go-sdk-decisions.md
  - by-subject/bifrost/quickstart/bifrost-quickstart-go-sdk-decisions-2.md
  - by-subject/bifrost/quickstart/bifrost-quickstart-go-sdk-decisions-4.md
---

# Decisions

> Source: https://docs.getbifrost.ai/quickstart/go-sdk/decisions.md · Verified against: docs.getbifrost.ai snapshot 2026-12-14 · Last reviewed: 2026-12-14 · Task: Use Decisions: Request.

## Request

| Field | Meaning |
| - | - |
| Input | The evidence: Text, Messages (text, image, and file parts; an image's ImageURL is a base64 data URL or an HTTP(S) URL, with an optional Detail; a file part, schemas.DecisionInputPartTypeFile, carries its bytes in Data.File or a location in URL, and its media type in MimeType, and is read by Gemini), or Structured (an object or array, passed to TypeSafe-based models as their state). Leave it empty to send a null state |
| Questions[].Type | DecisionTypePredicate (TypeSafe's noul), DecisionTypeChoice, or DecisionTypeScore |
| Questions[].Name | Optional; answers carry it back |
| Questions[].Instructions | *schemas.DecisionText: text (schemas.NewDecisionText("...")), or a structured value (&schemas.DecisionText{Structured: map[string]interface{}{...}}) that TypeSafe-based models receive as given and other models as JSON text |
| Questions[].Criteria | Predicate only: *schemas.DecisionCriteria with optional True and False descriptions, read by TypeSafe-based models |
| Questions[].Choices | Choice only: each choice's value (string or boolean) and description |
| Questions[].Levels | Score only: the ordered levels, each with a label and description |
| SafetyIdentifier | Stable end-user identifier, forwarded to models that accept one |

A model that cannot read part of a request (an image or any other non-text part sent to a TypeSafe or custom TypeSafe-based model) rejects that attempt with a 400, so a fallback can serve it. Fallbacks work like every other request type via the Fallbacks field.

A chat model with no native decisions endpoint (for example openai/gpt-4o-mini) returns unsupported_operation unless the compat plugin is registered with compat.Config{ConvertDecisionToResponses: true}, which emulates the answer through the model's Responses API. See [Decision-to-Responses Emulation](by-subject/bifrost/features/bifrost-features-compat-plugin.md).

## Answers

response.Answers follows the order of the questions. Each schemas.DecisionAnswer carries:

| Field | Meaning |
| - | - |
| Type | The question's type, or DecisionTypeRefusal when the model declined to answer |
| Name | The question's name, when it had one |
| Probability | Predicate answers: probability in \[0,1] that the condition is true |
| Choice | Choice answers: the chosen value |
| Score | Score answers: probability-weighted level index, which may fall between levels |
| Confidence | Model confidence, when supplied |
| Probabilities | Distribution over choices or levels, in question order, when supplied |
| Legend | Level index to description map for score answers, when supplied |

Probabilities entries carry each option's Value, its Label for score levels, and its Probability. For Laya's extra answer fields, see [Provider-Specific Fields](by-subject/bifrost/quickstart/bifrost-quickstart-gateway-decisions.md).

An array in Input.Structured is sent to TypeSafe-based models as a JSON array state. Over HTTP, though, an array input always reads as messages, so send structured arrays from the Go SDK, or wrap them in an object.
