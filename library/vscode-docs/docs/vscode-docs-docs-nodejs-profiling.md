---
title: "Performance Profiling JavaScript"
category: docs
audience: agent
tags: ["vscode-docs"]
source_url: https://code.visualstudio.com/docs/nodejs/profiling.md
last_reviewed: 2026-11-25
verified_against: "code.visualstudio.com snapshot 2026-10-12"
task: "Use Performance Profiling JavaScript."
relates_to:
  - by-subject/vscode-docs/docs/vscode-docs-docs-nodejs-profiling-2.md
---

# Performance Profiling JavaScript

> Source: https://code.visualstudio.com/docs/nodejs/profiling.md · Verified against: code.visualstudio.com snapshot 2026-10-12 · Last reviewed: 2026-11-25 · Task: Use Performance Profiling JavaScript.

Visual Studio Code supports collecting and viewing performance profiles for JavaScript programs. To get started, you'll first need to have the debugger configured for your [Node.js program](by-subject/vscode-docs/docs/vscode-docs-docs-nodejs-nodejs-debugging.md) or [browser app](by-subject/vscode-docs/docs/vscode-docs-docs-nodejs-browser-debugging.md).

## Types of profiles

Depending on what you want to optimize, there are different kinds of profiles you may want to take.

* CPU Profile - A CPU profile tells you where your program is spending its time while in JavaScript. Remember that, while you can wait on asynchronous promises or callbacks, only one JavaScript expression is executed at a time. The CPU profile collects about 10,000 samples per second to tell you which expression--if any--is being run at that moment.
* Heap Profile - A heap profile tells you how memory is allocated over time in your program. Allocating memory can be costly, and reducing the amount of memory your code allocates can lead to performance wins.
* Heap Snapshot - A heap snapshot is an instantaneous view of where your program has allocated memory. If you notice your program is using a lot of RAM and want to find out where it's coming from, a heap snapshot can be useful. Note that collecting a heap snapshot can take several minutes for more complex programs, and viewing heap snapshots is not currently supported in the built-in editor.

## Collecting a profile

To collect a profile, you'll need to be debugging your program. Once you are, you can collect a profile through a few methods:

* Using the 'record' button in the Call Stack view. This allows you to take CPU profiles, heap profiles, and heap snapshots.
* By calling console.profile() in your program. This will collect a CPU profile.

### Using the record button

Once you're debugging, switch to the Run and Debug view (kb(workbench.view.debug)), and find the Call Stack view. Hover over the session you want to debug, and select the Take Performance Profile button. You can also run this command from the Command Palette (kb(workbench.action.showCommands)).

Screenshot showing the button

VS Code will then ask what type of performance profile you'd like to take; pick the one that's relevant for you.

Finally, VS Code will ask when you want to stop taking a profile. You can choose to either:

* Take the profile until you stop it manually.
* Take the profile for a set duration.
* Take the profile until you hit a certain breakpoint.

If you chose the first option, you can stop the profile by clicking the big red "record" icon shown in the debug toolbar. After the profile is collected, the profile viewer will open automatically.

### Using console.profile

You can manually instrument your code using calls to console.profile to start a profile, and console.profileEnd to stop a profile. A CPU profile will be collected between these two call sites.

```js
console.profile();
doSomeVeryExpensiveWork();
console.profileEnd();
```

The resulting .cpuprofile will be saved in your workspace folder automatically. You can select that file to open it in the built-in profile viewer.
