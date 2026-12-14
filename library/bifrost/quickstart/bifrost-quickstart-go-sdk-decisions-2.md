---
title: "Decisions: Basic Example (cont. 1)"
category: quickstart
audience: agent
tags: ["bifrost"]
source_url: https://docs.getbifrost.ai/quickstart/go-sdk/decisions.md
last_reviewed: 2026-12-14
verified_against: "docs.getbifrost.ai snapshot 2026-12-14"
task: "Use Decisions: Basic Example (cont. 1)."
relates_to:
  - by-subject/bifrost/quickstart/bifrost-quickstart-go-sdk-decisions.md
  - by-subject/bifrost/quickstart/bifrost-quickstart-go-sdk-decisions-3.md
---

# Decisions

> Source: https://docs.getbifrost.ai/quickstart/go-sdk/decisions.md · Verified against: docs.getbifrost.ai snapshot 2026-12-14 · Last reviewed: 2026-12-14 · Task: Use Decisions: Basic Example (cont. 1).

## Basic Example (cont. 1)

```go theme={null}
package main

import (
	"context"
	"fmt"

	bifrost "github.com/maximhq/bifrost/core"
	"github.com/maximhq/bifrost/core/schemas"
)

func main() {
	client, err := bifrost.Init(context.Background(), schemas.BifrostConfig{
		Account: &MyAccount{},
	})
	if err != nil {
		panic(err)
	}
	defer client.Shutdown()

	ctx := schemas.NewBifrostContext(context.Background(), schemas.NoDeadline)

	input := "Customer message: I was double charged and nobody replied. I want a refund today."
	response, bifrostErr := client.DecisionRequest(ctx, &schemas.BifrostDecisionRequest{
		Provider: schemas.Typesafe,
		Model:    "jev-1.13.0",
		Input:    schemas.DecisionInput{Text: &input},
		Questions: []schemas.DecisionQuestion{
			{
				Type:         schemas.DecisionTypePredicate,
				Name:         schemas.Ptr("is_frustrated"),
				Instructions: schemas.NewDecisionText("Is the customer frustrated?"),
			},
			{
				Type:         schemas.DecisionTypeChoice,
				Name:         schemas.Ptr("category"),
				Instructions: schemas.NewDecisionText("Pick the ticket category"),
				Choices: []schemas.DecisionChoice{
					{Value: schemas.DecisionScalar{Str: schemas.Ptr("billing")}, Description: schemas.NewDecisionText("charges and refunds")},
					{Value: schemas.DecisionScalar{Str: schemas.Ptr("bug")}, Description: schemas.NewDecisionText("product defects")},
					{Value: schemas.DecisionScalar{Str: schemas.Ptr("other")}, Description: schemas.NewDecisionText("anything else")},
				},
			},
			{
				Type:         schemas.DecisionTypeScore,
				Name:         schemas.Ptr("urgency"),
				Instructions: schemas.NewDecisionText("Rate how urgently this needs a human reply"),
				Levels: []schemas.DecisionLevel{
					{Label: "low", Description: schemas.NewDecisionText("can wait a week")},
					{Label: "medium", Description: schemas.NewDecisionText("should be answered soon")},
					{Label: "high", Description: schemas.NewDecisionText("needs a reply today")},
				},
			},
		},
	})
	if bifrostErr != nil {
		panic(bifrostErr.Error.Message)
	}

	for _, answer := range response.Answers {
		// Name is unset for an unnamed question; a refusal carries no value.
		name := "(unnamed)"
		if answer.Name != nil {
			name = *answer.Name
		}
		switch {
		case answer.Type == schemas.DecisionTypeRefusal:
			fmt.Printf("%s: refused\n", name)
		case answer.Probability != nil:
			fmt.Printf("%s: %v\n", name, *answer.Probability)
		case answer.Choice != nil:
			// A choice is a string or a boolean; Key renders either.
			choice, _ := answer.Choice.Key()
			fmt.Printf("%s: %s\n", name, choice)
		case answer.Score != nil:
			fmt.Printf("%s: %v\n", name, *answer.Score)
		}
	}
}
```
