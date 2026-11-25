---
title: "logging — Logging facility for Python: Integration with the warnings module"
category: 3
audience: agent
tags: ["python"]
source_url: https://docs.python.org/3/library/logging.html
last_reviewed: 2026-11-25
verified_against: "docs.python.org 3 3.15.2 2026-11-25"
task: "Use logging — Logging facility for Python: Integration with the warnings module."
relates_to:
  - by-subject/python/3/python-3-library-logging.md
  - by-subject/python/3/python-3-library-logging-18.md
---

# logging — Logging facility for Python

> Source: https://docs.python.org/3/library/logging.html · Verified against: docs.python.org 3 3.15.2 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use logging — Logging facility for Python: Integration with the warnings module.

## Integration with the warnings module

The captureWarnings() function can be used to integrate logging with the [warnings](https://docs.python.org/3/library/warnings.html#module-warnings) module.   logging.captureWarnings(capture)

This function is used to turn the capture of warnings by logging on and off.

If capture is True, warnings issued by the [warnings](https://docs.python.org/3/library/warnings.html#module-warnings) module will be redirected to the logging system. Specifically, a warning will be formatted using [warnings.formatwarning()](https://docs.python.org/3/library/warnings.html#warnings.formatwarning) and the resulting string logged to a logger named 'py.warnings' with a severity of WARNING.

If capture is False, the redirection of warnings to the logging system will stop, and warnings will be redirected to their original destinations (i.e. those in effect before captureWarnings(True) was called).

See also  Module [logging.config](https://docs.python.org/3/library/logging.config.html#module-logging.config)

Configuration API for the logging module.  Module [logging.handlers](https://docs.python.org/3/library/logging.handlers.html#module-logging.handlers)

Useful handlers included with the logging module.  [PEP 282](https://peps.python.org/pep-0282/) - A Logging System

The proposal which described this feature for inclusion in the Python standard library.  [Original Python logging package](https://old.red-dove.com/python_logging.html)

This is the original source for the logging package. The version of the package available from this site is suitable for use with Python 1.5.2, 2.1.x and 2.2.x, which do not include the logging package in the standard library.
