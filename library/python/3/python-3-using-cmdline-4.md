---
title: "1. Command line and environment: 1.1.3. Miscellaneous options   -b (cont. 1)"
category: 3
audience: agent
tags: ["python"]
source_url: https://docs.python.org/3/using/cmdline.html
last_reviewed: 2026-11-25
verified_against: "docs.python.org 3 3.15.2 2026-11-25"
task: "Use 1. Command line and environment: 1.1.3. Miscellaneous options   -b (cont. 1)."
relates_to:
  - by-subject/python/3/python-3-using-cmdline.md
  - by-subject/python/3/python-3-using-cmdline-3.md
  - by-subject/python/3/python-3-using-cmdline-5.md
---

# 1. Command line and environment

> Source: https://docs.python.org/3/using/cmdline.html · Verified against: docs.python.org 3 3.15.2 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use 1. Command line and environment: 1.1.3. Miscellaneous options   -b (cont. 1).

## 1.1.3. Miscellaneous options   -b (cont. 1)

See also the -P and -I (isolated) options.    -i

Enter interactive mode after execution.

Using the -i option will enter interactive mode in any of the following circumstances:
- When a script is passed as first argument
- When the -c option is used
- When the -m option is used

Interactive mode will start even when [sys.stdin](by-subject/python/3/python-3-library-sys.md) does not appear to be a terminal. The PYTHONSTARTUP file is not read.

This can be useful to inspect global variables or a stack trace when a script raises an exception. See also PYTHONINSPECT.    -I

Run Python in isolated mode. This also implies -E, -P and -s options.

In isolated mode, Python does not prepend the potentially unsafe path [sys._path0](by-subject/python/3/python-3-library-sys.md) to [sys.path](by-subject/python/3/python-3-library-sys.md), and ignores all PYTHON* environment variables, e.g. PYTHONPATH and PYTHONHOME, that might be set. Further restrictions may be imposed to prevent the user from injecting malicious code.

Added in version 3.4.     -O

Remove assert statements and any code conditional on the value of [__debug__](https://docs.python.org/3/builtins/constants.html#debug__). Augment the filename for compiled ([bytecode](https://docs.python.org/3/glossary.html#term-bytecode)) files by adding .opt-1 before the .pyc extension (see [PEP 488](https://peps.python.org/pep-0488/)). See also PYTHONOPTIMIZE.

Changed in version 3.5: Modify .pyc filenames according to [PEP 488](https://peps.python.org/pep-0488/).     -OO

Do -O and also discard docstrings. Augment the filename for compiled ([bytecode](https://docs.python.org/3/glossary.html#term-bytecode)) files by adding .opt-2 before the .pyc extension (see [PEP 488](https://peps.python.org/pep-0488/)).

## 1.1.3. Miscellaneous options   -b (cont. 2)

Changed in version 3.5: Modify .pyc filenames according to [PEP 488](https://peps.python.org/pep-0488/).     -P

Don’t prepend the potentially unsafe path [sys._path0](by-subject/python/3/python-3-library-sys.md) to [sys.path](by-subject/python/3/python-3-library-sys.md).

See also the PYTHONSAFEPATH environment variable, and -E and -I (isolated) options.

Added in version 3.11.     -q

Don’t display the copyright and version messages even in interactive mode.

Added in version 3.2.     -R

Turn on hash randomization. This option only has an effect if the PYTHONHASHSEED environment variable is set to anything other than random, since hash randomization is enabled by default.

On previous versions of Python, this option turns on hash randomization, so that the [__hash__()](https://docs.python.org/3/reference/datamodel.html#object.__hash__) values of str and bytes objects are “salted” with an unpredictable random value. Although they remain constant within an individual Python process, they are not predictable between repeated invocations of Python.

Hash randomization is intended to provide protection against a denial-of-service caused by carefully chosen inputs that exploit the worst case performance of a dict construction, O(n2) complexity. See [https://ocert.org/advisories/ocert-2011-003.html](https://ocert.org/advisories/ocert-2011-003.html) for details.

PYTHONHASHSEED allows you to set a fixed value for the hash seed secret.

Added in version 3.2.3.

Changed in version 3.7: The option is no longer ignored.     -s

Don’t add the [user site-packages directory](https://docs.python.org/3/library/site.html#site.USER_SITE) to [sys.path](by-subject/python/3/python-3-library-sys.md).

See also PYTHONNOUSERSITE.

See also

[PEP 370](https://peps.python.org/pep-0370/) – Per user site-packages directory     -S
