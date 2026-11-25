---
title: "Wiki: Troubleshooting"
category: user
audience: agent
tags: ["gitlab"]
source_url: https://docs.gitlab.com/user/project/wiki
last_reviewed: 2026-11-25
verified_against: "docs.gitlab.com latest (NOT pinned to 18.11.11-ee) 2026-11-25"
task: "Use Wiki: Troubleshooting."
relates_to:
  - by-subject/gitlab/user/gitlab-user-project-wiki.md
  - by-subject/gitlab/user/gitlab-user-project-wiki-8.md
---

# Wiki

> Source: https://docs.gitlab.com/user/project/wiki · Verified against: docs.gitlab.com latest (NOT pinned to 18.11.11-ee) 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use Wiki: Troubleshooting.

## Troubleshooting

### Page slug rendering with Apache reverse proxy

Page slugs are encoded using the
[ERB::Util.url_encode](https://www.rubydoc.info/stdlib/erb/ERB%2FUtil.url_encode) method.
If you use an Apache reverse proxy, you can add a nocanon argument to the ProxyPass
line of your Apache configuration to ensure your page slugs render correctly.

### Recreate a project wiki with the Rails console

- Tier: Free, Premium, Ultimate
- Offering: GitLab Self-Managed, GitLab Dedicated

> [!warning]
> This operation deletes all data in the wiki.
>
> Any command that changes data directly could be damaging if not run correctly, or under the
> right conditions. We highly recommend running it in a test environment with a backup of the
> instance ready to be restored, just in case.

To clear all data from a project wiki and recreate it in a blank state:

1. Start a [Rails console session](https://docs.gitlab.com/administration/operations/rails_console.md#starting-a-rails-console-session).
1. Run these commands:

   ```ruby
   # Enter your project's path
   p = Project.find_by_full_path('<username-or-group>/<project-name>')

   # This command deletes the wiki project from the filesystem.
   p.wiki.repository.remove

   # Refresh the wiki repository state.
   p.wiki.repository.expire_exists_cache
   ```

All data from the wiki has been cleared, and the wiki is ready for use.

## Related topics

- [Wiki settings for administrators](https://docs.gitlab.com/administration/wikis/_index.md)
- [Project wikis API](https://docs.gitlab.com/api/wikis.md)
- [Group wikis API](https://docs.gitlab.com/api/group_wikis.md)
- [Group repository storage moves API](https://docs.gitlab.com/api/group_repository_storage_moves.md)
- [Wiki keyboard shortcuts](by-subject/gitlab/user/gitlab-user-shortcuts.md)
- [GitLab Flavored Markdown](by-subject/gitlab/user/gitlab-user-markdown.md)
- [AsciiDoc](by-subject/gitlab/user/gitlab-user-asciidoc.md)
