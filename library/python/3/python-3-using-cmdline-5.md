---
title: "1. Command line and environment: 1.1.3. Miscellaneous options   -b (cont. 3)"
category: 3
audience: agent
tags: ["python"]
source_url: https://docs.python.org/3/using/cmdline.html
last_reviewed: 2026-11-25
verified_against: "docs.python.org 3 3.15.2 2026-11-25"
task: "Use 1. Command line and environment: 1.1.3. Miscellaneous options   -b (cont. 3)."
relates_to:
  - by-subject/python/3/python-3-using-cmdline.md
  - by-subject/python/3/python-3-using-cmdline-4.md
  - by-subject/python/3/python-3-using-cmdline-6.md
---

# 1. Command line and environment

> Source: https://docs.python.org/3/using/cmdline.html · Verified against: docs.python.org 3 3.15.2 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use 1. Command line and environment: 1.1.3. Miscellaneous options   -b (cont. 3).

## 1.1.3. Miscellaneous options   -b (cont. 3)

Disable the import of the module [site](https://docs.python.org/3/library/site.html#module-site) and the site-dependent manipulations of [sys.path](by-subject/python/3/python-3-library-sys.md) that it entails. Also disable these manipulations if site is explicitly imported later (call [site.main()](https://docs.python.org/3/library/site.html#site.main) if you want them to be triggered).    -u

Force the stdout and stderr streams to be unbuffered. This option has no effect on the stdin stream.

See also PYTHONUNBUFFERED.

Changed in version 3.7: The text layer of the stdout and stderr streams now is unbuffered.     -v

Print a message each time a module is initialized, showing the place (filename or built-in module) from which it is loaded. When given twice (-vv), print a message for each file that is checked for when searching for a module. Also provides information on module cleanup at exit.

Changed in version 3.10: The [site](https://docs.python.org/3/library/site.html#module-site) module reports the site-specific paths and .pth files being processed.

See also PYTHONVERBOSE.    -W arg

Warning control. Python’s warning machinery by default prints warning messages to [sys.stderr](by-subject/python/3/python-3-library-sys.md).

The simplest settings apply a particular action unconditionally to all warnings emitted by a process (even those that are otherwise ignored by default):

```
-Wdefault  # Warn once per call location
-Werror    # Convert to exceptions
-Walways   # Warn every time
-Wall      # Same as -Walways
-Wmodule   # Warn once per calling module
-Wonce     # Warn once per Python process
-Wignore   # Never warn

```

The action names can be abbreviated as desired and the interpreter will resolve them to the appropriate action name. For example, -Wi is the same as -Wignore.

The full form of argument is:

```
action:message:category:module:lineno

```

## 1.1.3. Miscellaneous options   -b (cont. 4)

Empty fields match all values; trailing empty fields may be omitted. For example -W ignore::DeprecationWarning ignores all DeprecationWarning warnings.

The action field is as explained above but only applies to warnings that match the remaining fields.

The message field must match the start of the warning message; this match is case-insensitive. If it starts and ends with a forward slash (/), it specifies a regular expression, otherwise it specifies a literal string.

The category field matches the warning category (ex: DeprecationWarning). This must be a class name; the match test whether the actual warning category of the message is a subclass of the specified warning category.

The module field matches the (fully qualified) module name; this match is case-sensitive. If it starts and ends with a forward slash (/), it specifies a regular expression that the start of the fully qualified module name must match, otherwise it specifies a literal string that the fully qualified module name must be equal to.

The lineno field matches the line number, where zero matches all line numbers and is thus equivalent to an omitted line number.

Multiple -W options can be given; when a warning matches more than one option, the action for the last matching option is performed. Invalid -W options are ignored (though, a warning message is printed about invalid options when the first warning is issued).

Warnings can also be controlled using the PYTHONWARNINGS environment variable and from within a Python program using the [warnings](https://docs.python.org/3/library/warnings.html#module-warnings) module. For example, the [warnings.filterwarnings()](https://docs.python.org/3/library/warnings.html#warnings.filterwarnings) function can be used to use a regular expression on the warning message.

See [The Warnings Filter](https://docs.python.org/3/library/warnings.html#warning-filter) and [Describing Warning Filters](https://docs.python.org/3/library/warnings.html#describing-warning-filters) for more details.
