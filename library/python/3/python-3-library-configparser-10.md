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
  - by-subject/python/3/python-3-library-configparser-9.md
  - by-subject/python/3/python-3-library-configparser-11.md
---

# configparser — Configuration file parser

> Source: https://docs.python.org/3/library/configparser.html · Verified against: docs.python.org 3 3.15.2 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use configparser — Configuration file parser: ConfigParser Objects   class configparser.ConfigParser(defaults=None, dict_typ.

## ConfigParser Objects   class configparser.ConfigParser(defaults=None, dict_type=dict, allow_no_value=False, *, delimiters=('=', ':'), comment_prefixes=('#', ';'), inline_comment_prefixes=None, strict=True, empty_lines_in_values=True, default_section=configparser.DEFAULTSECT, interpolation=BasicInterpolation(), converters={}, allow_unnamed_section=False)

The main configuration parser. When defaults is given, it is initialized into the dictionary of intrinsic defaults. When dict_type is given, it will be used to create the dictionary objects for the list of sections, for the options within a section, and for the default values.

When delimiters is given, it is used as the set of substrings that divide keys from values. When comment_prefixes is given, it will be used as the set of substrings that prefix comments in otherwise empty lines. Comments can be indented. When inline_comment_prefixes is given, it will be used as the set of substrings that prefix comments in non-empty lines.

When strict is True (the default), the parser won’t allow for any section or option duplicates while reading from a single source (file, string or dictionary), raising DuplicateSectionError or DuplicateOptionError. When empty_lines_in_values is False (default: True), each empty line marks the end of an option. Otherwise, internal empty lines of a multiline option are kept as part of the value. When allow_no_value is True (default: False), options without values are accepted; the value held for these is None and they are serialized without the trailing delimiter.

When default_section is given, it specifies the name for the special section holding default values for other sections and interpolation purposes (normally named "DEFAULT"). This value can be retrieved and changed at runtime using the default_section instance attribute. This won’t re-evaluate an already parsed config file, but will be used when writing parsed settings to a new config file.
