---
title: "GitLab quick actions: `iteration`"
category: user
audience: agent
tags: ["gitlab"]
source_url: https://docs.gitlab.com/user/project/quick_actions
last_reviewed: 2026-10-06
verified_against: "docs.gitlab.com latest (NOT pinned to 18.11.11-ee) 2026-10-06"
task: "Use GitLab quick actions: `iteration`."
relates_to: ["gitlab-user-project-quick-actions", "gitlab-user-project-quick-actions-5", "gitlab-user-project-quick-actions-7"]
---

# GitLab quick actions

> Source: https://docs.gitlab.com/user/project/quick_actions · Verified against: docs.gitlab.com latest (NOT pinned to 18.11.11-ee) 2026-10-06 · Last reviewed: 2026-10-06 · Task: Use GitLab quick actions: `iteration`.

## `iteration`

Set the iteration.

Availability:

- Incident
- Issue

Parameters:

- `*iteration:<iteration ID> or <iteration name>`: Set to a specific iteration by ID or name.
- `[cadence:<iteration cadence ID> or <iteration cadence name>] <--current or --next>`: Set to the current or next iteration of a specific cadence.
- `--current` or `--next`: Set to the current or next iteration when a group has one iteration cadence.

Examples:

- Set to a specific iteration by name:

  ```plaintext
  /iteration *iteration:"Late in July"
  ```

- Set to current iteration of a cadence:

  ```plaintext
  /iteration [cadence:"Team cadence"] --current
  ```

- Set to next iteration when group has one cadence:

  ```plaintext
  /iteration --next
  ```

Additional details:

- To remove the iteration, use [`/remove_iteration`](#remove_iteration).

## `label`

Add one or more labels.

Availability:

- Epic
- Incident
- Issue
- Merge request
- Task
- Objective
- Key Result

Parameters:

- `~label1 ~label2`: One or more label names.
  Label names can also start without a tilde (`~`), but mixed syntax is not supported.

Examples:

- Add a single label:

  ```plaintext
  /label ~bug
  ```

- Add multiple labels:

  ```plaintext
  /label ~bug ~"high priority"
  ```

- Add labels without tilde:

  ```plaintext
  /label bug "high priority"
  ```

Additional details:

- Labels with a space in the name must be in double quotation marks.
- `/labels` is an alias for `/label`.
- To remove labels, use [`/unlabel`](#unlabel).
- To replace labels, use [`/relabel`](#relabel).

## `link`

Add a link and description to linked resources in an incident.

Availability:

- Incident

Examples:

- Add a linked resource:

  ```plaintext
  /link
  ```

Additional details:

- For more information, see [linked resources](../../operations/incident_management/linked_resources.md).

## `lock`

Lock the discussions.

Availability:

- Epic
- Incident
- Issue
- Merge request

Examples:

- Lock discussions:

  ```plaintext
  /lock
  ```

Additional details:

- To unlock the discussions, use [`/unlock`](#unlock).

## `merge`

Merge the changes.

Availability:

- Merge request

Examples:

- Merge the merge request:

  ```plaintext
  /merge
  ```

Additional details:

- Depending on the project setting, this might be [when the pipeline succeeds](merge_requests/auto_merge.md), or adding to a [merge train](../../ci/pipelines/merge_trains.md).

## `milestone`

{{< history >}}

- [Introduced](https://gitlab.com/groups/gitlab-org/-/work_items/329) for epics in GitLab 18.2.

{{< /history >}}

Set the milestone.

Availability:

- Epic
- Incident
- Issue
- Merge request

Parameters:

- `%milestone`: The milestone name. Must be prefixed with `%`.

Examples:

- Set milestone:

  ```plaintext
  /milestone %"Sprint 1"
  ```

Additional details:

- To remove the milestone, use [`/remove_milestone`](#remove_milestone).

## `move`

Move the work item to another group or project.

Availability:

- Epic
- Incident
- Issue

Parameters:

- `<path/to/group_or_project>`: The path to the target group or project.
- `[type:<work item type>]` (optional): The work item type to use in the target
  namespace. When omitted, the source work item type is preserved.
  Multi-word type names (for example, `Key Result`) do not need quoting because
  `]` terminates the value.

Examples:

- Move to another project:

  ```plaintext
  /move group/project
  ```

- Move to another project and convert to a specific work item type:

  ```plaintext
  /move group/project [type:Issue]
  ```

- Move with a multi-word type name:

  ```plaintext
  /move group/project [type:Key Result]
  ```

Additional details:
