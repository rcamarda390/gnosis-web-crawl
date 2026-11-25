---
title: "Integrated browser: Use an external browser"
category: docs
audience: agent
tags: ["vscode-docs"]
source_url: https://code.visualstudio.com/docs/debugtest/integrated-browser.md
last_reviewed: 2026-11-25
verified_against: "code.visualstudio.com snapshot 2026-11-25"
task: "Use Integrated browser: Use an external browser."
relates_to:
  - by-subject/vscode-docs/docs/vscode-docs-docs-debugtest-integrated-browser.md
  - by-subject/vscode-docs/docs/vscode-docs-docs-debugtest-integrated-browser-3.md
---

# Integrated browser

> Source: https://code.visualstudio.com/docs/debugtest/integrated-browser.md · Verified against: code.visualstudio.com snapshot 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use Integrated browser: Use an external browser.

## Use an external browser

By default, localhost links, such as localhost, 127.0.0.1, and [::1], and all-interfaces links, such as 0.0.0.0 and [::], open in the integrated browser when you select them in the terminal, chat, or other parts of VS Code.

To open these links in an external browser instead, disable the setting(workbench.browser.openLocalhostLinks) setting. By default, VS Code uses your operating system's default browser. To use a different browser, set setting(workbench.externalBrowser) to edge, chrome, firefox, or the absolute path to a browser executable.

To open links to other sites in the integrated browser, configure the setting(workbench.externalUriOpeners) setting. For example, route links to your company's sites to the integrated browser:

```json
{
  "workbench.externalUriOpeners": {
    "*.contoso.com": "workbench.integratedBrowser"
  }
}
```

Use "*" as the pattern to match all HTTP and HTTPS domains.

You can still open the integrated browser explicitly with the commands and UI actions described in Open the browser.

If you don't plan to use the integrated browser, you can also:

* Set setting(workbench.browser.showInTitleBar) to false to hide the integrated browser button from the title bar.
* Disable setting(workbench.browser.enableChatTools) to prevent chat agents from using browser tools to open and interact with pages in the integrated browser.

## Navigation

The browser supports http://, https://, and file:// URLs. Use the address bar to navigate to any URL, or use in-page links to navigate within a site.

* Normal navigation and anchor links work as expected
* kbstyle(Ctrl+click) (kbstyle(Cmd+click) on macOS) opens links in a new browser tab
* Popups are blocked, but new tabs are allowed

## Correct misspelled words

When you type in an editable field, the integrated browser underlines misspelled words. Right-click a misspelled word and select a suggested correction.

To save a word to the browser dictionary, select Add to Dictionary. This action is only available when the browser uses persistent global or workspace session storage. Spelling suggestions remain available in ephemeral storage, but dictionary changes can't be saved.

## Address bar and suggestions

When you select the address bar, a suggestions picker opens to help you navigate. On a new browser tab, the picker opens automatically. Type a URL and press kbstyle(Enter) to navigate. As you type, the picker filters your favorites and other suggestions.

To focus the address bar and open the picker at any time, run the Browser: Focus URL Input command or press kb(browser.focusUrlInput).

Screenshot of a popup around the browser URL bar showing favorites and opened tabs.

You can control the picker with the keyboard:

* Press kbstyle(Esc) to close the picker and switch to a plain input. Type to reopen the picker, press kbstyle(Enter) to navigate, or press kbstyle(Esc) again to focus the loaded page.
* Press kbstyle(Tab) to move focus along the browser toolbar.

## Search the web

You can search the web from the address bar, just like in a regular browser. Use the setting(workbench.browser.searchEngine) setting to choose a search engine: Bing, Google, Yahoo, or DuckDuckGo. The default value none disables web search and treats your input as a URL only.

When web search is enabled, the picker offers a search option based on what you type. Text that is clearly not a URL, such as a phrase with spaces, shows only a search option. A clear URL offers navigation first, then search. Ambiguous input that could be either offers search first, then navigation.

## Favorites

To favorite the current page, open the address bar and select the star icon. The star icon stays visible in the address bar to indicate that the page is favorited. Favorited pages appear in the suggestions picker and filter as you type. Select a favorite to navigate to it.

Screenshot of the integrated browser highlighting a star button labeled "Add to Favorites" in the browser URL bar.
