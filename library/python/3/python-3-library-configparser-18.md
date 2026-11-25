---
title: "configparser — Configuration file parser: Exceptions   exception configparser.Error"
category: 3
audience: agent
tags: ["python"]
source_url: https://docs.python.org/3/library/configparser.html
last_reviewed: 2026-11-25
verified_against: "docs.python.org 3 3.15.2 2026-11-25"
task: "Use configparser — Configuration file parser: Exceptions   exception configparser.Error."
relates_to:
  - by-subject/python/3/python-3-library-configparser.md
  - by-subject/python/3/python-3-library-configparser-17.md
---

# configparser — Configuration file parser

> Source: https://docs.python.org/3/library/configparser.html · Verified against: docs.python.org 3 3.15.2 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use configparser — Configuration file parser: Exceptions   exception configparser.Error.

## Exceptions   exception configparser.Error

Base class for all other configparser exceptions.    exception configparser.NoSectionError

Exception raised when a specified section is not found.    exception configparser.DuplicateSectionError

Exception raised if add_section() is called with the name of a section that is already present or in strict parsers when a section if found more than once in a single input file, string or dictionary.

Changed in version 3.2: Added the optional source and lineno attributes and parameters to __init__().     exception configparser.DuplicateOptionError

Exception raised by strict parsers if a single option appears twice during reading from a single file, string or dictionary. This catches misspellings and case sensitivity-related errors, e.g. a dictionary may have two keys representing the same case-insensitive configuration key.    exception configparser.NoOptionError

Exception raised when a specified option is not found in the specified section.    exception configparser.InterpolationError

Base class for exceptions raised when problems occur performing string interpolation.    exception configparser.InterpolationDepthError

Exception raised when string interpolation cannot be completed because the number of iterations exceeds MAX_INTERPOLATION_DEPTH. Subclass of InterpolationError.    exception configparser.InterpolationMissingOptionError

Exception raised when an option referenced from a value does not exist. Subclass of InterpolationError.    exception configparser.InterpolationSyntaxError

Exception raised when the source text into which substitutions are made does not conform to the required syntax. Subclass of InterpolationError.    exception configparser.MissingSectionHeaderError

## Exceptions   exception configparser.Error (cont. 1)

Exception raised when attempting to parse a file which has no section headers.    exception configparser.ParsingError

Exception raised when errors occur attempting to parse a file.

Changed in version 3.12: The filename attribute and __init__() constructor argument were removed. They have been available using the name source since 3.2.     exception configparser.MultilineContinuationError

Exception raised when a key without a corresponding value is continued with an indented line.

Added in version 3.13.     exception configparser.UnnamedSectionDisabledError

Exception raised when attempting to use the UNNAMED_SECTION without enabling it.

Added in version 3.14.      exception configparser.InvalidWriteError

Exception raised when an attempted ConfigParser.write() would not be parsed accurately with a future ConfigParser.read() call.

Ex: Writing a key beginning with the ConfigParser.SECTCRE pattern would parse as a section header when read. Attempting to write this will raise this exception.

Added in version 3.14.

Footnotes   [1] (1,2,3,4,5,6,7,8,9,10,11)

Config parsers allow for heavy customization. If you are interested in changing the behaviour outlined by the footnote reference, consult the Customizing Parser Behaviour section.
