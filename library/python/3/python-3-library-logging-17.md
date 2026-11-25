---
title: "logging — Logging facility for Python: Module-Level Functions (cont. 5)"
category: 3
audience: agent
tags: ["python"]
source_url: https://docs.python.org/3/library/logging.html
last_reviewed: 2026-11-25
verified_against: "docs.python.org 3 3.15.2 2026-11-25"
task: "Use logging — Logging facility for Python: Module-Level Functions (cont. 5)."
relates_to:
  - by-subject/python/3/python-3-library-logging.md
  - by-subject/python/3/python-3-library-logging-16.md
  - by-subject/python/3/python-3-library-logging-18.md
---

# logging — Logging facility for Python

> Source: https://docs.python.org/3/library/logging.html · Verified against: docs.python.org 3 3.15.2 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use logging — Logging facility for Python: Module-Level Functions (cont. 5).

## Module-Level Functions (cont. 5)

|  Format |   Description |
|  filename |   Specifies that a [FileHandler](https://docs.python.org/3/library/logging.handlers.html#logging.FileHandler) be created, using the specified filename, rather than a [StreamHandler](https://docs.python.org/3/library/logging.handlers.html#logging.StreamHandler). |
|  filemode |   If filename is specified, open the file in this [mode](https://docs.python.org/3/builtins/functions.html#filemodes). Defaults to 'a'. |
|  format |   Use the specified format string for the handler. Defaults to attributes levelname, name and message separated by colons. |
|  datefmt |   Use the specified date/time format, as accepted by [time.strftime()](https://docs.python.org/3/library/time.html#time.strftime). |
|  style |   If format is specified, use this style for the format string. One of '%', '{' or '$' for [printf-style](https://docs.python.org/3/builtins/stdtypes.html#old-string-formatting), [str.format()](https://docs.python.org/3/builtins/stdtypes.html#str.format) or [string.Template](https://docs.python.org/3/library/string.html#string.Template) respectively. Defaults to '%'. |
|  level |   Set the root logger level to the specified level. |
|  stream |   Use the specified stream to initialize the [StreamHandler](https://docs.python.org/3/library/logging.handlers.html#logging.StreamHandler). Note that this argument is incompatible with filename - if both are present, a ValueError is raised. |
|  handlers |   If specified, this should be an iterable of already created handlers to add to the root logger. Any handlers which don’t already have a formatter set will be assigned the default formatter created in this function. Note that this argument is incompatible with filename or stream - if both are present, a ValueError is raised. |
|  force |   If this keyword argument is specified as true, any existing handlers attached to the root logger are removed and closed, before carrying out the configuration as specified by the other arguments. |
|  encoding |   If this keyword argument is specified along with filename, its value is used when the [FileHandler](https://docs.python.org/3/library/logging.handlers.html#logging.FileHandler) is created, and thus used when opening the output file. |

## Module-Level Functions (cont. 6)

|  Format |   Description |
|  filename |   Specifies that a [FileHandler](https://docs.python.org/3/library/logging.handlers.html#logging.FileHandler) be created, using the specified filename, rather than a [StreamHandler](https://docs.python.org/3/library/logging.handlers.html#logging.StreamHandler). |
|  errors |   If this keyword argument is specified along with filename, its value is used when the [FileHandler](https://docs.python.org/3/library/logging.handlers.html#logging.FileHandler) is created, and thus used when opening the output file. If not specified, the value ‘backslashreplace’ is used. Note that if None is specified, it will be passed as such to [open()](https://docs.python.org/3/builtins/functions.html#open), which means that it will be treated the same as passing ‘errors’. |
|  formatter |   If specified, set this formatter instance (see Formatter Objects) for all involved handlers. If not specified, the default is to create and use an instance of logging.Formatter based on arguments format, datefmt and style. When formatter is specified together with any of the three arguments format, datefmt and style, a ValueError is raised to signal that these arguments would lose meaning otherwise. |

Changed in version 3.2: The style argument was added.

Changed in version 3.3: The handlers argument was added. Additional checks were added to catch situations where incompatible arguments are specified (e.g. handlers together with stream or filename, or stream together with filename).

Changed in version 3.8: The force argument was added.

Changed in version 3.9: The encoding and errors arguments were added.

Changed in version 3.15: The formatter argument was added.     logging.shutdown()

Informs the logging system to perform an orderly shutdown by flushing and closing all handlers. This should be called at application exit and no further use of the logging system should be made after this call.
