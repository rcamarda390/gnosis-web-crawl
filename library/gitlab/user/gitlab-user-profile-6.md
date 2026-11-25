---
title: "User account: Cookies used for sign-in"
category: user
audience: agent
tags: ["gitlab"]
source_url: https://docs.gitlab.com/user/profile
last_reviewed: 2026-11-25
verified_against: "docs.gitlab.com latest (NOT pinned to 18.11.11-ee) 2026-11-25"
task: "Use User account: Cookies used for sign-in."
relates_to:
  - by-subject/gitlab/user/gitlab-user-profile.md
  - by-subject/gitlab/user/gitlab-user-profile-5.md
---

# User account

> Source: https://docs.gitlab.com/user/profile · Verified against: docs.gitlab.com latest (NOT pinned to 18.11.11-ee) 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use User account: Cookies used for sign-in.

## Cookies used for sign-in

When you sign in, three cookies are set:

- A session cookie called _gitlab_session.
  This cookie has no set expiration date. However, it expires based on its session_expire_delay.
- A session cookie called gitlab_user.
  This cookie is used by the [marketing site](https://about.gitlab.com/) to determine if a user has an active GitLab session. No user information is passed to the cookie and it expires two weeks from login.
- A persistent cookie called remember_user_token, which is set only if you selected Remember me on the sign-in page.

When you close your browser, the _gitlab_session and gitlab_user cookies are usually cleared client-side.
When it expires or isn't available, GitLab:

- Uses the remember_user_token cookie to get you a new _gitlab_session cookie and keep you signed in, even if you close your browser.
- Sets the gitlab_user to true.

When both the remember_user_token and _gitlab_session cookies are gone or expired, you must sign in again.

> [!note]
> When any session is signed out, or when a session is revoked
> from the [active sessions list](https://docs.gitlab.com/user/active_sessions.md), all Remember me tokens are revoked.
> While other sessions remain active, the Remember me feature doesn't restore
> a session if the browser is closed or the existing session expires.

## Related topics

- [Create users](by-subject/gitlab/user/gitlab-user-profile-account-create-accounts.md)
- [Sign in to your GitLab account](https://docs.gitlab.com/administration/auth/_index.md)
- [Locked user accounts](https://docs.gitlab.com/security/unlock_user.md)
- [Change your password](https://docs.gitlab.com/user/user_passwords.md)
- Receive emails for:
  - [Sign-ins from unknown IP addresses or devices](https://docs.gitlab.com/user/notifications.md#notifications-for-unknown-sign-ins)
  - [Attempted sign-ins using incorrect verification codes](https://docs.gitlab.com/user/notifications.md#notifications-for-attempted-sign-ins-using-incorrect-verification-codes)
- Manage applications that can [use GitLab as an OAuth provider](https://docs.gitlab.com/integration/oauth_provider.md)
- Manage [personal access tokens](https://docs.gitlab.com/user/personal_access_tokens.md) to access your account through the API and authorized applications
- Manage [SSH keys](https://docs.gitlab.com/ssh.md) to access your account by using SSH
- [Change the syntax highlighting theme](https://docs.gitlab.com/user/preferences.md#change-the-syntax-highlighting-theme)
- [View your active sessions](https://docs.gitlab.com/user/active_sessions.md) and revoke any of them if necessary
