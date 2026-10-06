---
title: "Projects: Configuration (cont. 3)"
category: enterprise
audience: agent
tags: ["bifrost"]
source_url: https://docs.getbifrost.ai/enterprise/projects.md
last_reviewed: 2026-10-06
verified_against: "docs.getbifrost.ai snapshot 2026-10-06"
task: "Use Projects: Configuration (cont. 3)."
relates_to: ["bifrost-enterprise-projects", "bifrost-enterprise-projects-7", "bifrost-enterprise-projects-9"]
---

# Projects

> Source: https://docs.getbifrost.ai/enterprise/projects.md · Verified against: docs.getbifrost.ai snapshot 2026-10-06 · Last reviewed: 2026-10-06 · Task: Use Projects: Configuration (cont. 3).

## Configuration (cont. 3)

    <Frame>
      <img src="https://mintcdn.com/bifrost/_vR9dXnL03_QyG4k/media/ui-project-members-tab.png?fit=max&auto=format&n=_vR9dXnL03_QyG4k&q=85&s=6f0b32af034445c93f1fb53e3cc32ae2" alt="Members tab with per-member spend, token and request cap meters" width="3492" height="2366" data-path="media/ui-project-members-tab.png" />
    </Frame>

    **Add Members** takes users one at a time, or snapshots a team's current roster as a convenience. Under an equal split the sheet previews what every member's share becomes before and after, at every tier, so a roster change is never a surprise.

    <Frame>
      <img src="https://mintcdn.com/bifrost/_vR9dXnL03_QyG4k/media/ui-add-project-members.png?fit=max&auto=format&n=_vR9dXnL03_QyG4k&q=85&s=e07246e06c12f937db8df33bfad13d0c" alt="Add members sheet with user picker, team snapshot option and equal-share before-and-after preview" width="3492" height="2366" data-path="media/ui-add-project-members.png" />
    </Frame>

    Clicking a member opens their usage, grouped project then provider then model. From there, **Edit Caps** gives that member their own cap on any budget or rate limit the project holds, as an amount or a percentage, with a live preview translating between the two. This is available only under `No split`.

    <Frame>
      <img src="https://mintcdn.com/bifrost/_vR9dXnL03_QyG4k/media/ui-edit-member-caps.png?fit=max&auto=format&n=_vR9dXnL03_QyG4k&q=85&s=bf648cbd88bf66a8b4093e72d1034517" alt="Edit member caps sheet with amount or percentage unit selectors and live preview" width="3492" height="2366" data-path="media/ui-edit-member-caps.png" />
    </Frame>

    Removing a member takes their caps with them and, under an equal split, redivides the rest.

    ### Enabling, expiring and deleting

    The **Enabled** switch is on the list row and in the edit sheet; disabling asks for confirmation, since every request naming the project will be refused. Expiry is a field on the edit sheet.

## Configuration (cont. 4)

    Deleting a project removes its providers, budgets and the spend recorded against them, and removes its members' access through it. Log rows keep the attribution they already carry.
  </Tab>

  <Tab title="config.json">
    Projects can be declared in `governance.projects`, which is useful for seeding the same set of projects across environments.

    ```json theme={null}
    {
      "governance": {
        "projects": [
          {
            "name": "claude-eval",
            "description": "Q3 evaluation of Anthropic models",
            "access_rule": "union",
            "membership_mode": "explicit",
            "accounting_mode": "project_only",
            "split_policy": "equal",
            "calendar_aligned": true,
            "budgets": [
              { "max_limit": 5000, "reset_duration": "1Q" }
            ],
            "provider_configs": [
              {
                "provider_name": "anthropic",
                "all_models_allowed": true
              }
            ]
          }
        ]
      }
    }
    ```

    <Note>
      Membership cannot be declared in the file. A project declared here starts with no members, and the schema rejects a `members` key. Add the roster from the dashboard or the API. Virtual MCPs can be assigned with `virtual_mcps`, but only by database-assigned id, so a file meant to be portable across environments should leave those to the dashboard or the API too.
    </Note>

    Projects are reconciled by **name**: a name the database does not have is created, and a name it does have is updated only when the declaration has actually changed, so dashboard edits survive until the file changes. Edits keep spend, and a child the file stops declaring is removed. With `source_of_truth` set to `config.json`, declarations always overwrite the database and projects the file does not declare are deleted, members included.
