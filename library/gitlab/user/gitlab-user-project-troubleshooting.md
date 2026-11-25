---
title: "Troubleshooting projects"
category: user
audience: agent
tags: ["gitlab"]
source_url: https://docs.gitlab.com/user/project/troubleshooting
last_reviewed: 2026-11-25
verified_against: "docs.gitlab.com latest (NOT pinned to 18.11.11-ee) 2026-10-06"
task: "Use Troubleshooting projects."
relates_to:
  - by-subject/gitlab/user/gitlab-user-project-troubleshooting-2.md
---

# Troubleshooting projects

> Source: https://docs.gitlab.com/user/project/troubleshooting · Verified against: docs.gitlab.com latest (NOT pinned to 18.11.11-ee) 2026-10-06 · Last reviewed: 2026-11-25 · Task: Use Troubleshooting projects.

When working with projects, you might encounter the following issues, or require alternate methods to complete specific tasks.

## An error occurred while fetching commit data

When you visit a project, the message An error occurred while fetching commit data might be displayed
if you use an ad blocker in your browser. The solution is to disable your ad blocker
for the GitLab instance you are trying to access.

## Find projects using an SQL query

While in [a Rails console session](https://docs.gitlab.com/administration/operations/rails_console.md#starting-a-rails-console-session), you can find and store an array of projects based on a SQL query:

```ruby
# Finds projects that end with '%ject'
projects = Project.find_by_sql("SELECT * FROM projects WHERE name LIKE '%ject'")
=> [#<Project id:12 root/my-first-project>>, #<Project id:13 root/my-second-project>>]
```

## Clear a project's or repository's cache

If a project or repository has been updated but the state is not reflected in the UI, you might need to clear the project's or repository's cache.
You can do so through [a Rails console session](https://docs.gitlab.com/administration/operations/rails_console.md#starting-a-rails-console-session) and one of the following:

> [!warning]
> Commands that change data can cause damage if not run correctly or under the right conditions. Always run commands in a test environment first and have a backup instance ready to restore.

```ruby
## Clear project cache
ProjectCacheWorker.perform_async(project.id)

## Clear repository .exists? cache
project.repository.expire_exists_cache
```

## Find projects that are pending deletion

If you need to find all projects marked for deletion but that have not yet been deleted,
[start a Rails console session](https://docs.gitlab.com/administration/operations/rails_console.md#starting-a-rails-console-session) and run the following:

```ruby
projects = Project.where(pending_delete: true)
projects.each do |p|
  puts "Project ID: #{p.id}"
  puts "Project name: #{p.name}"
  puts "Repository path: #{p.repository.full_path}"
end
```

### Transfer a project using console

If transferring a project through the UI or API is not working, you can attempt the transfer in a [Rails console session](https://docs.gitlab.com/administration/operations/rails_console.md#starting-a-rails-console-session).

```ruby
p = Project.find_by_full_path('<project_path>')

# To set the owner of the project
current_user = p.creator

# Namespace where you want this to be moved
namespace = Namespace.find_by_full_path("<new_namespace>")

Projects::TransferService.new(p, current_user).execute(namespace)
```

## Project transfer stuck in transfer_in_progress or transfer_scheduled state

A project transfer can stall when the asynchronous transfer job fails, for example due to
lock contention or statement timeouts. Retrying the transfer returns:

Unable to initiate transfer. The project may already have a transfer in progress.

In GitLab 19.1 and later, retry the transfer. GitLab reschedules the transfer even when the
project namespace is still in the transfer_in_progress or transfer_scheduled state.

In GitLab versions earlier than 19.1, cancel the stale transfer state in a
[Rails console session](https://docs.gitlab.com/administration/operations/rails_console.md#starting-a-rails-console-session)
before you retry the transfer:

> [!warning]
> Commands that change data can cause damage if not run correctly or under the right conditions.
> Always run commands in a test environment first and have a backup instance ready to restore.

```ruby
Project.find_by_full_path('<group>/<project_name>').project_namespace.cancel_transfer!
```
