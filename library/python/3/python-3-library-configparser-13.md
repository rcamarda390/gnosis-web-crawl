---
title: "configparser — Configuration file parser: ConfigParser Objects   class configparser.ConfigParser(defaults=None, dict_typ"
category: 3
audience: agent
tags: ["python"]
source_url: https://docs.python.org/3/library/configparser.html
last_reviewed: 2026-11-25
verified_against: "docs.python.org 3 3.15.2 2026-11-25"
task: "Use configparser — Configuration file parser: ConfigParser Objects   class configparser.ConfigParser(defaults=None, dict_typ."
relates_to:
  - by-subject/python/3/python-3-library-configparser.md
  - by-subject/python/3/python-3-library-configparser-12.md
  - by-subject/python/3/python-3-library-configparser-14.md
---

# configparser — Configuration file parser

> Source: https://docs.python.org/3/library/configparser.html · Verified against: docs.python.org 3 3.15.2 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use configparser — Configuration file parser: ConfigParser Objects   class configparser.ConfigParser(defaults=None, dict_typ.

## ConfigParser Objects   class configparser.ConfigParser(defaults=None, dict_type=dict, allow_no_value=False, *, delimiters=('=', ':'), comment_prefixes=('#', ';'), inline_comment_prefixes=None, strict=True, empty_lines_in_values=True, default_section=configparser.DEFAULTSECT, interpolation=BasicInterpolation(), converters={}, allow_unnamed_section=False) (cont. 3)

If the given section exists, and contains the given option, return [True](https://docs.python.org/3/builtins/constants.html#True); otherwise return [False](https://docs.python.org/3/builtins/constants.html#False). If the specified section is [None](https://docs.python.org/3/builtins/constants.html#None) or an empty string, DEFAULT is assumed.    read(filenames, encoding=None)

Attempt to read and parse an iterable of filenames, returning a list of filenames which were successfully parsed.

If filenames is a string, a [bytes](https://docs.python.org/3/builtins/stdtypes.html#bytes) object or a [path-like object](https://docs.python.org/3/glossary.html#term-path-like-object), it is treated as a single filename. If a file named in filenames cannot be opened, that file will be ignored. This is designed so that you can specify an iterable of potential configuration file locations (for example, the current directory, the user’s home directory, and some system-wide directory), and all existing configuration files in the iterable will be read.

If none of the named files exist, the ConfigParser instance will contain an empty dataset. An application which requires initial values to be loaded from a file should load the required file or files using read_file() before calling read() for any optional files:

```
import configparser, os

config = configparser.ConfigParser()
config.read_file(open('defaults.cfg'))
config.read(['site.cfg', os.path.expanduser('~/.myapp.cfg')],
            encoding='cp1250')

```

Changed in version 3.2: Added the encoding parameter. Previously, all files were read using the default encoding for [open()](https://docs.python.org/3/builtins/functions.html#open).

Changed in version 3.6.1: The filenames parameter accepts a [path-like object](https://docs.python.org/3/glossary.html#term-path-like-object).

Changed in version 3.7: The filenames parameter accepts a [bytes](https://docs.python.org/3/builtins/stdtypes.html#bytes) object.     read_file(f, source=None)

Read and parse configuration data from f which must be an iterable yielding Unicode strings (for example files opened in text mode).
