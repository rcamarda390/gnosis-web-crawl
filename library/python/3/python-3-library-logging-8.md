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
  - by-subject/python/3/python-3-library-logging-7.md
  - by-subject/python/3/python-3-library-logging-9.md
---

# logging — Logging facility for Python

> Source: https://docs.python.org/3/library/logging.html · Verified against: docs.python.org 3 3.15.2 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use logging — Logging facility for Python: Formatter Objects   class logging.Formatter(fmt=None, datefmt=None, style='%', va.

## Formatter Objects   class logging.Formatter(fmt=None, datefmt=None, style='%', validate=True, *, defaults=None)

Responsible for converting a LogRecord to an output string to be interpreted by a human or external system.  Parameters:
- fmt ([str](https://docs.python.org/3/builtins/stdtypes.html#str)) – A format string in the given style for the logged output as a whole. The possible mapping keys are drawn from the LogRecord object’s LogRecord attributes. If not specified, '%(message)s' is used, which is just the logged message.
- datefmt ([str](https://docs.python.org/3/builtins/stdtypes.html#str)) – A format string for the date/time portion of the logged output. If not specified, the default described in formatTime() is used.
- style ([str](https://docs.python.org/3/builtins/stdtypes.html#str)) – Can be one of '%', '{' or '$' and determines how the format string will be merged with its data: using one of [printf-style String Formatting](https://docs.python.org/3/builtins/stdtypes.html#old-string-formatting) (%), [str.format()](https://docs.python.org/3/builtins/stdtypes.html#str.format) ({) or [string.Template](https://docs.python.org/3/library/string.html#string.Template) ($). This only applies to fmt (e.g. '%(message)s' versus '{message}'), not to the actual log messages passed to the logging methods. However, there are [other ways](https://docs.python.org/3/howto/logging-cookbook.html#formatting-styles) to use {- and $-formatting for log messages.
- validate ([bool](https://docs.python.org/3/builtins/functions.html#bool)) – If True (the default), incorrect or mismatched fmt and style will raise a [ValueError](https://docs.python.org/3/builtins/exceptions.html#ValueError); for example, logging.Formatter('%(asctime)s - %(message)s', style='{').
- defaults ([dict](https://docs.python.org/3/builtins/stdtypes.html#dict)[ [str](https://docs.python.org/3/builtins/stdtypes.html#str), [Any](by-subject/python/3/python-3-library-typing.md)]) – A dictionary with default values to use in custom fields. For example, logging.Formatter('%(ip)s %(message)s', defaults={"ip": None})

Changed in version 3.2: Added the style parameter.

Changed in version 3.8: Added the validate parameter.

Changed in version 3.10: Added the defaults parameter.    format(record)

## Formatter Objects   class logging.Formatter(fmt=None, datefmt=None, style='%', validate=True, *, defaults=None) (cont. 1)

The record’s attribute dictionary is used as the operand to a string formatting operation. Returns the resulting string. Before formatting the dictionary, a couple of preparatory steps are carried out. The message attribute of the record is computed using msg % args. If the formatting string contains '(asctime)', formatTime() is called to format the event time. If there is exception information, it is formatted using formatException() and appended to the message. Note that the formatted exception information is cached in attribute exc_text. This is useful because the exception information can be pickled and sent across the wire, but you should be careful if you have more than one Formatter subclass which customizes the formatting of exception information. In this case, you will have to clear the cached value (by setting the exc_text attribute to None) after a formatter has done its formatting, so that the next formatter to handle the event doesn’t use the cached value, but recalculates it afresh.

If stack information is available, it’s appended after the exception information, using formatStack() to transform it if necessary.    formatTime(record, datefmt=None)

This method should be called from [format()](https://docs.python.org/3/builtins/functions.html#format) by a formatter which wants to make use of a formatted time. This method can be overridden in formatters to provide for any specific requirement, but the basic behavior is as follows: if datefmt (a string) is specified, it is used with [time.strftime()](https://docs.python.org/3/library/time.html#time.strftime) to format the creation time of the record. Otherwise, the format ‘%Y-%m-%d %H:%M:%S,uuu’ is used, where the uuu part is a millisecond value and the other letters are as per the time.strftime() documentation. An example time in this format is 2003-01-23 00:29:50,411. The resulting string is returned.
