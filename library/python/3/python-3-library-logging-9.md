---
title: "logging — Logging facility for Python: Formatter Objects   class logging.Formatter(fmt=None, datefmt=None, style='%', va"
category: 3
audience: agent
tags: ["python"]
source_url: https://docs.python.org/3/library/logging.html
last_reviewed: 2026-11-25
verified_against: "docs.python.org 3 3.15.2 2026-11-25"
task: "Use logging — Logging facility for Python: Formatter Objects   class logging.Formatter(fmt=None, datefmt=None, style='%', va."
relates_to:
  - by-subject/python/3/python-3-library-logging.md
  - by-subject/python/3/python-3-library-logging-8.md
  - by-subject/python/3/python-3-library-logging-10.md
---

# logging — Logging facility for Python

> Source: https://docs.python.org/3/library/logging.html · Verified against: docs.python.org 3 3.15.2 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use logging — Logging facility for Python: Formatter Objects   class logging.Formatter(fmt=None, datefmt=None, style='%', va.

## Formatter Objects   class logging.Formatter(fmt=None, datefmt=None, style='%', validate=True, *, defaults=None) (cont. 2)

This function uses a user-configurable function to convert the creation time to a tuple. By default, [time.localtime()](https://docs.python.org/3/library/time.html#time.localtime) is used; to change this for a particular formatter instance, set the converter attribute to a function with the same signature as time.localtime() or [time.gmtime()](https://docs.python.org/3/library/time.html#time.gmtime). To change it for all formatters, for example if you want all logging times to be shown in GMT, set the converter attribute in the Formatter class.

Changed in version 3.3: Previously, the default format was hard-coded as in this example: 2010-09-06 22:38:15,292 where the part before the comma is handled by a strftime format string ('%Y-%m-%d %H:%M:%S'), and the part after the comma is a millisecond value. Because strftime does not have a format placeholder for milliseconds, the millisecond value is appended using another format string, '%s,%03d' — and both of these format strings have been hardcoded into this method. With the change, these strings are defined as class-level attributes which can be overridden at the instance level when desired. The names of the attributes are default_time_format (for the strftime format string) and default_msec_format (for appending the millisecond value).

Changed in version 3.9: The default_msec_format can be None.     formatException(exc_info)

Formats the specified exception information (a standard exception tuple as returned by [sys.exc_info()](by-subject/python/3/python-3-library-sys.md)) as a string. This default implementation just uses [traceback.print_exception()](https://docs.python.org/3/library/traceback.html#traceback.print_exception). The resulting string is returned.    formatStack(stack_info)

Formats the specified stack information (a string as returned by [traceback.print_stack()](https://docs.python.org/3/library/traceback.html#traceback.print_stack), but with the last newline removed) as a string. This default implementation just returns the input value.     class logging.BufferingFormatter(linefmt=None)

## Formatter Objects   class logging.Formatter(fmt=None, datefmt=None, style='%', validate=True, *, defaults=None) (cont. 3)

A base formatter class suitable for subclassing when you want to format a number of records. You can pass a Formatter instance which you want to use to format each line (that corresponds to a single record). If not specified, the default formatter (which just outputs the event message) is used as the line formatter.   formatHeader(records)

Return a header for a list of records. The base implementation just returns the empty string. You will need to override this method if you want specific behaviour, e.g. to show the count of records, a title or a separator line.    formatFooter(records)

Return a footer for a list of records. The base implementation just returns the empty string. You will need to override this method if you want specific behaviour, e.g. to show the count of records or a separator line.    format(records)

Return formatted text for a list of records. The base implementation just returns the empty string if there are no records; otherwise, it returns the concatenation of the header, each record formatted with the line formatter, and the footer.
