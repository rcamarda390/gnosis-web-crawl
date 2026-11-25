---
title: "logging — Logging facility for Python: LogRecord Objects (cont. 1)"
category: 3
audience: agent
tags: ["python"]
source_url: https://docs.python.org/3/library/logging.html
last_reviewed: 2026-11-25
verified_against: "docs.python.org 3 3.15.2 2026-11-25"
task: "Use logging — Logging facility for Python: LogRecord Objects (cont. 1)."
relates_to:
  - by-subject/python/3/python-3-library-logging.md
  - by-subject/python/3/python-3-library-logging-10.md
  - by-subject/python/3/python-3-library-logging-12.md
---

# logging — Logging facility for Python

> Source: https://docs.python.org/3/library/logging.html · Verified against: docs.python.org 3 3.15.2 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use logging — Logging facility for Python: LogRecord Objects (cont. 1).

## LogRecord Objects (cont. 1)

The primary information is passed in msg and args, which are combined using msg % args to create the message attribute of the record.  Parameters:
- name ([str](https://docs.python.org/3/builtins/stdtypes.html#str)) – The name of the logger used to log the event represented by this LogRecord. Note that the logger name in the LogRecord will always have this value, even though it may be emitted by a handler attached to a different (ancestor) logger.
- level ([int](https://docs.python.org/3/builtins/functions.html#int)) – The numeric level of the logging event (such as 10 for DEBUG, 20 for INFO, etc). Note that this is converted to two attributes of the LogRecord: levelno for the numeric value and levelname for the corresponding level name.
- pathname ([str](https://docs.python.org/3/builtins/stdtypes.html#str)) – The full string path of the source file where the logging call was made.
- lineno ([int](https://docs.python.org/3/builtins/functions.html#int)) – The line number in the source file where the logging call was made.
- msg ([Any](by-subject/python/3/python-3-library-typing.md)) – The event description message, which can be a %-format string with placeholders for variable data, or an arbitrary object (see [Using arbitrary objects as messages](https://docs.python.org/3/howto/logging.html#arbitrary-object-messages)).
- args ([tuple](https://docs.python.org/3/builtins/stdtypes.html#tuple) | [dict](https://docs.python.org/3/builtins/stdtypes.html#dict)[ [str](https://docs.python.org/3/builtins/stdtypes.html#str), [Any](by-subject/python/3/python-3-library-typing.md)]) – Variable data to merge into the msg argument to obtain the event description.
- exc_info ([tuple](https://docs.python.org/3/builtins/stdtypes.html#tuple)[ [type](https://docs.python.org/3/builtins/functions.html#type)[ [BaseException](https://docs.python.org/3/builtins/exceptions.html#BaseException)], BaseException, [types.TracebackType](https://docs.python.org/3/library/types.html#types.TracebackType)] | [None](https://docs.python.org/3/builtins/constants.html#None)) – An exception tuple with the current exception information, as returned by [sys.exc_info()](by-subject/python/3/python-3-library-sys.md), or None if no exception information is available.

## LogRecord Objects (cont. 2)

- func ([str](https://docs.python.org/3/builtins/stdtypes.html#str) | [None](https://docs.python.org/3/builtins/constants.html#None)) – The name of the function or method from which the logging call was invoked.
- sinfo ([str](https://docs.python.org/3/builtins/stdtypes.html#str) | [None](https://docs.python.org/3/builtins/constants.html#None)) – A text string representing stack information from the base of the stack in the current thread, up to the logging call.      getMessage()

Returns the message for this LogRecord instance after merging any user-supplied arguments with the message. If the user-supplied message argument to the logging call is not a string, [str()](https://docs.python.org/3/builtins/stdtypes.html#str) is called on it to convert it to a string. This allows use of user-defined classes as messages, whose __str__ method can return the actual format string to be used.

Changed in version 3.2: The creation of a LogRecord has been made more configurable by providing a factory which is used to create the record. The factory can be set using getLogRecordFactory() and setLogRecordFactory() (see this for the factory’s signature).

This functionality can be used to inject your own values into a LogRecord at creation time. You can use the following pattern:

```
old_factory = logging.getLogRecordFactory()

def record_factory(*args, **kwargs):
    record = old_factory(*args, **kwargs)
    record.custom_attribute = 0xdecafbad
    return record

logging.setLogRecordFactory(record_factory)

```

With this pattern, multiple factories could be chained, and as long as they don’t overwrite each other’s attributes or unintentionally overwrite the standard attributes listed above, there should be no surprises.
