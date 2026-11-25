---
title: "subprocess — Subprocess management: Security Considerations"
category: 3
audience: agent
tags: ["python"]
source_url: https://docs.python.org/3/library/subprocess.html
last_reviewed: 2026-11-25
verified_against: "docs.python.org 3 3.15.2 2026-11-25"
task: "Use subprocess — Subprocess management: Security Considerations."
relates_to:
  - by-subject/python/3/python-3-library-subprocess.md
  - by-subject/python/3/python-3-library-subprocess-9.md
  - by-subject/python/3/python-3-library-subprocess-11.md
---

# subprocess — Subprocess management

> Source: https://docs.python.org/3/library/subprocess.html · Verified against: docs.python.org 3 3.15.2 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use subprocess — Subprocess management: Security Considerations.

## Security Considerations

Unlike some other popen functions, this library will not implicitly choose to call a system shell. This means that all characters, including shell metacharacters, can safely be passed to child processes. If the shell is invoked explicitly, via shell=True, it is the application’s responsibility to ensure that all whitespace and metacharacters are quoted appropriately to avoid [shell injection](https://en.wikipedia.org/wiki/Shell_injection#Shell_injection) vulnerabilities. On [some platforms](https://docs.python.org/3/library/shlex.html#shlex-quote-warning), it is possible to use [shlex.quote()](https://docs.python.org/3/library/shlex.html#shlex.quote) for this escaping.

On Windows, batch files (*.bat or *.cmd) may be launched by the operating system in a system shell regardless of the arguments passed to this library. This could result in arguments being parsed according to shell rules, but without any escaping added by Python. If you are intentionally launching a batch file with arguments from untrusted sources, consider passing shell=True to allow Python to escape special characters. See [gh-114539](https://github.com/python/cpython/issues/114539) for additional discussion.

## Popen Objects

Instances of the Popen class have the following methods:   Popen.poll()

Check if child process has terminated. Set and return returncode attribute. Otherwise, returns None.    Popen.wait(timeout=None)

Wait for child process to terminate. Set and return returncode attribute.

If the process does not terminate after timeout seconds, raise a TimeoutExpired exception. It is safe to catch this exception and retry the wait.

Note

This will deadlock when using stdout=PIPE or stderr=PIPE and the child process generates enough output to a pipe such that it blocks waiting for the OS pipe buffer to accept more data. Use Popen.communicate() when using pipes to avoid that.

Note

When timeout is not None and the platform supports it, an efficient event-driven mechanism is used to wait for process termination:
- Linux >= 5.3 uses [os.pidfd_open()](by-subject/python/3/python-3-library-os.md) + [select.poll()](https://docs.python.org/3/library/select.html#select.poll)
- macOS and other BSD variants use [select.kqueue()](https://docs.python.org/3/library/select.html#select.kqueue) + KQ_FILTER_PROC + KQ_NOTE_EXIT
- Windows uses WaitForSingleObject

If none of these mechanisms are available, the function falls back to a busy loop (non-blocking call and short sleeps).

Note

Use the [asyncio](https://docs.python.org/3/library/asyncio.html#module-asyncio) module for an asynchronous wait: see [asyncio.create_subprocess_exec](https://docs.python.org/3/library/asyncio-subprocess.html#asyncio.create_subprocess_exec).

Changed in version 3.3: timeout was added.

Changed in version 3.15: if timeout is not None, use efficient event-driven implementation on Linux >= 5.3 and macOS / BSD.     Popen.communicate(input=None, timeout=None)
