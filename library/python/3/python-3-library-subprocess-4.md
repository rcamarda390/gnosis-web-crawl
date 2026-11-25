---
title: "subprocess — Subprocess management: Frequently Used Arguments"
category: 3
audience: agent
tags: ["python"]
source_url: https://docs.python.org/3/library/subprocess.html
last_reviewed: 2026-11-25
verified_against: "docs.python.org 3 3.15.2 2026-11-25"
task: "Use subprocess — Subprocess management: Frequently Used Arguments."
relates_to:
  - by-subject/python/3/python-3-library-subprocess.md
  - by-subject/python/3/python-3-library-subprocess-3.md
  - by-subject/python/3/python-3-library-subprocess-5.md
---

# subprocess — Subprocess management

> Source: https://docs.python.org/3/library/subprocess.html · Verified against: docs.python.org 3 3.15.2 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use subprocess — Subprocess management: Frequently Used Arguments.

## Frequently Used Arguments

To support a wide variety of use cases, the Popen constructor (and the convenience functions) accept a large number of optional arguments. For most typical use cases, many of these arguments can be safely left at their default values. The arguments that are most commonly needed are:

args is required for all calls and should be a string, or a sequence of program arguments. Providing a sequence of arguments is generally preferred, as it allows the module to take care of any required escaping and quoting of arguments (e.g. to permit spaces in file names). If passing a single string, either shell must be [True](https://docs.python.org/3/builtins/constants.html#True) (see below) or else the string must simply name the program to be executed without specifying any arguments.

stdin, stdout and stderr specify the executed program’s standard input, standard output and standard error file handles, respectively. Valid values are None, PIPE, DEVNULL, an existing file descriptor (a positive integer), and an existing [file object](https://docs.python.org/3/glossary.html#term-file-object) with a valid file descriptor. With the default settings of None, no redirection will occur. PIPE indicates that a new pipe to the child should be created. DEVNULL indicates that the special file [os.devnull](by-subject/python/3/python-3-library-os.md) will be used. Additionally, stderr can be STDOUT, which indicates that the stderr data from the child process should be captured into the same file handle as for stdout.

If encoding or errors are specified, or text (also known as universal_newlines) is true, the file objects stdin, stdout and stderr will be opened in text mode using the encoding and errors specified in the call or the defaults for [io.TextIOWrapper](by-subject/python/3/python-3-library-io.md).

## Frequently Used Arguments (cont. 1)

For stdin, line ending characters '\n' in the input will be converted to the default line separator [os.linesep](by-subject/python/3/python-3-library-os.md). For stdout and stderr, all line endings in the output will be converted to '\n'. For more information see the documentation of the [io.TextIOWrapper](by-subject/python/3/python-3-library-io.md) class when the newline argument to its constructor is None.

If text mode is not used, stdin, stdout and stderr will be opened as binary streams. No encoding or line ending conversion is performed.

Changed in version 3.6: Added the encoding and errors parameters.

Changed in version 3.7: Added the text parameter as an alias for universal_newlines.

Note

The newlines attribute of the file objects Popen.stdin, Popen.stdout and Popen.stderr are not updated by the Popen.communicate() method.

If shell is True, the specified command will be executed through the shell. This can be useful if you are using Python primarily for the enhanced control flow it offers over most system shells and still want convenient access to other shell features such as shell pipes, filename wildcards, environment variable expansion, and expansion of ~ to a user’s home directory. However, note that Python itself offers implementations of many shell-like features (in particular, [glob](by-subject/python/3/python-3-library-glob.md), [fnmatch](https://docs.python.org/3/library/fnmatch.html#module-fnmatch), [os.walk()](by-subject/python/3/python-3-library-os.md), [os.path.expandvars()](https://docs.python.org/3/library/os.path.html#os.path.expandvars), [os.path.expanduser()](https://docs.python.org/3/library/os.path.html#os.path.expanduser), and [shutil](by-subject/python/3/python-3-library-shutil.md)).

Changed in version 3.3: When universal_newlines is True, the class uses the encoding [locale.getpreferredencoding(False)](https://docs.python.org/3/library/locale.html#locale.getpreferredencoding) instead of locale.getpreferredencoding(). See the [io.TextIOWrapper](by-subject/python/3/python-3-library-io.md) class for more information on this change.

Note

## Frequently Used Arguments (cont. 2)

Read the Security Considerations section before using shell=True.

These options, along with all of the other options, are described in more detail in the Popen constructor documentation.
