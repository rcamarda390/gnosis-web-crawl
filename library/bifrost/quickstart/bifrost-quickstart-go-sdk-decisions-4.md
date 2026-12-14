---
title: "Decisions: Migrating from the Map Form"
category: quickstart
audience: agent
tags: ["bifrost"]
source_url: https://docs.getbifrost.ai/quickstart/go-sdk/decisions.md
last_reviewed: 2026-12-14
verified_against: "docs.getbifrost.ai snapshot 2026-12-14"
task: "Use Decisions: Migrating from the Map Form."
relates_to:
  - by-subject/bifrost/quickstart/bifrost-quickstart-go-sdk-decisions.md
  - by-subject/bifrost/quickstart/bifrost-quickstart-go-sdk-decisions-3.md
---

# Decisions

> Source: https://docs.getbifrost.ai/quickstart/go-sdk/decisions.md · Verified against: docs.getbifrost.ai snapshot 2026-12-14 · Last reviewed: 2026-12-14 · Task: Use Decisions: Migrating from the Map Form.

## Migrating from the Map Form

> [!WARNING]
>
> The map form (State, questions and answers keyed by name, Kind/Criteria) is deprecated. The Go SDK only has the shape above, so code written against the old types no longer compiles; move it to the new fields using the table below. The HTTP map form is still served at /v1/decisions for now, but new and existing integrations should switch.

| Before | Now |
| - | - |
| State interface{} | Input schemas.DecisionInput: Text for a string, Structured for an object or array |
| Questions map[string]DecisionQuestion | Questions []DecisionQuestion, each with an optional Name |
| DecisionQuestion.Kind: DecisionKindNoul, DecisionKindChoice, DecisionKindScore | DecisionQuestion.Type: DecisionTypePredicate, DecisionTypeChoice, DecisionTypeScore |
| Instructions interface{} | Instructions *DecisionText |
| Criteria interface{} for noul (true/false map), choice (option → description map), and score (description list) | Criteria *DecisionCriteria (predicate), Choices []DecisionChoice (choice), Levels []DecisionLevel (score) |
| Answers map[string]DecisionAnswer | Answers []DecisionAnswer, in question order |
| DecisionAnswer.Kind and Value interface{} | DecisionAnswer.Type and Probability, Choice, or Score by type |
| Probabilities map[string]float64 | Probabilities []DecisionProbability |

Score levels are identified by their position in Levels, as the earlier criteria list was: a Probabilities entry's Value is the level index.
