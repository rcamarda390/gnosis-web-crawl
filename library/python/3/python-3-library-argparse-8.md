---
title: "argparse — Parser for command-line options, arguments and subcommands: suggest_on_error"
category: 3
audience: agent
tags: ["python"]
source_url: https://docs.python.org/3/library/argparse.html
last_reviewed: 2026-11-25
verified_against: "docs.python.org 3 3.15.2 2026-11-25"
task: "Use argparse — Parser for command-line options, arguments and subcommands: suggest_on_error."
relates_to:
  - by-subject/python/3/python-3-library-argparse.md
  - by-subject/python/3/python-3-library-argparse-7.md
  - by-subject/python/3/python-3-library-argparse-9.md
---

# argparse — Parser for command-line options, arguments and subcommands

> Source: https://docs.python.org/3/library/argparse.html · Verified against: docs.python.org 3 3.15.2 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use argparse — Parser for command-line options, arguments and subcommands: suggest_on_error.

## suggest_on_error

By default, when a user passes an invalid argument choice or subparser name, ArgumentParser will exit with error info and provide suggestions for mistyped arguments. The error message will list the permissible argument choices (if specified) or subparser names, along with a “maybe you meant” suggestion if a close match is found. Note that this only applies for arguments when the choices specified are strings:

```
>>> parser = argparse.ArgumentParser(suggest_on_error=True)
>>> parser.add_argument('--action', choices=['debug', 'dryrun'])
>>> parser.parse_args(['--action', 'debugg'])
usage: tester.py [-h] [--action {debug,dryrun}]
tester.py: error: argument --action: invalid choice: 'debugg', maybe you meant 'debug'? (choose from debug, dryrun)

```

You can disable suggestions by setting suggest_on_error to False.

Added in version 3.14.

Changed in version 3.15: Changed default value of suggest_on_error from False to True.

## color

By default, the help message is printed in color using [ANSI escape sequences](https://en.wikipedia.org/wiki/ANSI_escape_code). If you want plain text help messages, you can disable this [in your local environment](by-subject/python/3/python-3-using-cmdline.md), or in the argument parser itself by setting color to False:

```
>>> parser = argparse.ArgumentParser(description='Process some integers.',
...                                  color=False)
>>> parser.add_argument('--action', choices=['sum', 'max'])
>>> parser.add_argument('integers', metavar='N', type=int, nargs='+',
...                     help='an integer for the accumulator')
>>> parser.parse_args(['--help'])

```

Note that when color=True, colored output depends on both environment variables and terminal capabilities. However, if color=False, colored output is always disabled, even if environment variables like FORCE_COLOR are set.

Added in version 3.14.

To highlight inline code in your description, epilog, or argument help text, you can use single or double backticks:

```
>>> parser = argparse.ArgumentParser(
...     formatter_class=argparse.RawDescriptionHelpFormatter,
...     description='Run ``python -m myapp`` to start.',
...     epilog='''Examples:
...   `python -m myapp --verbose`
...   ``python -m myapp --config settings.json``
... ''')
>>> parser.add_argument('--foo', help='set the `foo` value')

```

When colors are enabled, the text inside backticks will be displayed in a distinct color to help examples stand out. When colors are disabled, backticks are preserved as-is, which is readable in plain text.

Added in version 3.15.
