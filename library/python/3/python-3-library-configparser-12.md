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
  - by-subject/python/3/python-3-library-configparser-11.md
  - by-subject/python/3/python-3-library-configparser-13.md
---

# configparser — Configuration file parser

> Source: https://docs.python.org/3/library/configparser.html · Verified against: docs.python.org 3 3.15.2 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use configparser — Configuration file parser: ConfigParser Objects   class configparser.ConfigParser(defaults=None, dict_typ.

## ConfigParser Objects   class configparser.ConfigParser(defaults=None, dict_type=dict, allow_no_value=False, *, delimiters=('=', ':'), comment_prefixes=('#', ';'), inline_comment_prefixes=None, strict=True, empty_lines_in_values=True, default_section=configparser.DEFAULTSECT, interpolation=BasicInterpolation(), converters={}, allow_unnamed_section=False) (cont. 2)

Changed in version 3.1: The default dict_type is [collections.OrderedDict](by-subject/python/3/python-3-library-collections.md).

Changed in version 3.2: allow_no_value, delimiters, comment_prefixes, strict, empty_lines_in_values, default_section and interpolation were added.

Changed in version 3.5: The converters argument was added.

Changed in version 3.7: The defaults argument is read with read_dict(), providing consistent behavior across the parser: non-string keys and values are implicitly converted to strings.

Changed in version 3.8: The default dict_type is [dict](https://docs.python.org/3/builtins/stdtypes.html#dict), since it now preserves insertion order.

Changed in version 3.13: Raise a MultilineContinuationError when allow_no_value is True, and a key without a value is continued with an indented line.

Changed in version 3.13: The allow_unnamed_section argument was added.    defaults()

Return a dictionary containing the instance-wide defaults.    sections()

Return a list of the sections available; the default section is not included in the list.    add_section(section)

Add a section named section to the instance. If a section by the given name already exists, DuplicateSectionError is raised. If the default section name is passed, [ValueError](https://docs.python.org/3/builtins/exceptions.html#ValueError) is raised. The name of the section must be a string; if not, [TypeError](https://docs.python.org/3/builtins/exceptions.html#TypeError) is raised.

Changed in version 3.2: Non-string section names raise [TypeError](https://docs.python.org/3/builtins/exceptions.html#TypeError).     has_section(section)

Indicates whether the named section is present in the configuration. The default section is not acknowledged.    options(section)

Return a list of options available in the specified section.    has_option(section, option)
