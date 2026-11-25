---
title: "Troubleshooting projects: Delete a project using console"
category: user
audience: agent
tags: ["gitlab"]
source_url: https://docs.gitlab.com/user/project/troubleshooting
last_reviewed: 2026-11-25
verified_against: "docs.gitlab.com latest (NOT pinned to 18.11.11-ee) 2026-10-06"
task: "Use Troubleshooting projects: Delete a project using console."
relates_to:
  - by-subject/gitlab/user/gitlab-user-project-troubleshooting.md
---

# Troubleshooting projects

> Source: https://docs.gitlab.com/user/project/troubleshooting · Verified against: docs.gitlab.com latest (NOT pinned to 18.11.11-ee) 2026-10-06 · Last reviewed: 2026-11-25 · Task: Use Troubleshooting projects: Delete a project using console.

## Delete a project using console

If a project cannot be deleted, you can attempt to delete it through [Rails console](https://docs.gitlab.com/administration/operations/rails_console.md#starting-a-rails-console-session).

> [!warning]
> Commands that change data can cause damage if not run correctly or under the right conditions. Always run commands in a test environment first and have a backup instance ready to restore.

```ruby
project = Project.find_by_full_path('<project_path>')
user = User.find_by_username('<username>')
Projects::DestroyService.new(project, user, {}).execute
```

If this fails, display why it doesn't work with:

```ruby
project = Project.find_by_full_path('<project_path>')
project.deletion_error
```

## Toggle a feature for all projects within a group

While toggling a feature in a project can be done through the [projects API](https://docs.gitlab.com/api/projects.md),
you might need to do this for a large number of projects.

To toggle a specific feature, you can [start a Rails console session](https://docs.gitlab.com/administration/operations/rails_console.md#starting-a-rails-console-session)
and run the following function:

> [!warning]
> Commands that change data can cause damage if not run correctly or under the right conditions. Always run commands in a test environment first and have a backup instance ready to restore.

```ruby
projects = Group.find_by_name('_group_name').projects
projects.each do |p|
  ## replace <feature-name> with the appropriate feature name in all instances
  state = p.<feature-name>

  if state != 0
    puts "#{p.name} has <feature-name> already enabled. Skipping..."
  else
    puts "#{p.name} didn't have <feature-name> enabled. Enabling..."
    p.project_feature.update!(<feature-name>: ProjectFeature::PRIVATE)
  end
end
```

To find features that can be toggled, run pp p.project_feature.
Available permission levels are listed in
[concerns/featurable.rb](https://gitlab.com/gitlab-org/gitlab/blob/master/app/models/concerns/featurable.rb).

## Support knowledge base

If you're still having issues, see the [GitLab Support knowledge base](https://support.gitlab.com/hc/en-us/).
