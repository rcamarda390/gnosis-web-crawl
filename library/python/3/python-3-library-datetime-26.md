---
title: "datetime — Basic date and time types: strftime() and strptime() format codes (cont. 1)"
category: 3
audience: agent
tags: ["python"]
source_url: https://docs.python.org/3/library/datetime.html
last_reviewed: 2026-11-25
verified_against: "docs.python.org 3 3.15.2 2026-11-25"
task: "Use datetime — Basic date and time types: strftime() and strptime() format codes (cont. 1)."
relates_to:
  - by-subject/python/3/python-3-library-datetime.md
  - by-subject/python/3/python-3-library-datetime-25.md
  - by-subject/python/3/python-3-library-datetime-27.md
---

# datetime — Basic date and time types

> Source: https://docs.python.org/3/library/datetime.html · Verified against: docs.python.org 3 3.15.2 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use datetime — Basic date and time types: strftime() and strptime() format codes (cont. 1).

## strftime() and strptime() format codes (cont. 1)

|  Directive |   Meaning |   Example |   Notes |
|  %a |   Weekday as locale’s abbreviated name. |     Sun, Mon, …, Sat (en_US);  So, Mo, …, Sa (de_DE)   |   (1) |
|  %A |   Weekday as locale’s full name. |     Sunday, Monday, …, Saturday (en_US);  Sonntag, Montag, …, Samstag (de_DE)   |   (1) |
|  %b |   Month as locale’s abbreviated name. |     Jan, Feb, …, Dec (en_US);  Jan, Feb, …, Dez (de_DE)   |   (1) |
|  %B |   Month as locale’s full name. |     January, February, …, December (en_US);  Januar, Februar, …, Dezember (de_DE)   |   (1) |
|  %c |   Locale’s appropriate date and time representation. |     Tue Aug 16 21:30:00 1988 (en_US);  Di 16 Aug 21:30:00 1988 (de_DE)   |   (1) |
|  %C |   The year divided by 100 and truncated to an integer as a zero-padded decimal number. |   01, 02, …, 99 |   (0) |
|  %d |   Day of the month as a zero-padded decimal number. |   01, 02, …, 31 |   (9), (10) |
|  %D |   Equivalent to %m/%d/%y. |   11/28/25 |   (9) |
|  %e |   The day of the month as a space-padded decimal number. |   ␣1, ␣2, …, 31 |   (10) |
|  %F |   Equivalent to %Y-%m-%d, the ISO 8601 format. |   2025-10-11, 1001-12-30 |   |
|  %g |   Last 2 digits of ISO 8601 year representing the year that contains the greater part of the ISO week (%V). |   00, 01, …, 99 |   (0) |
|  %G |   ISO 8601 year with century representing the year that contains the greater part of the ISO week (%V). |   0001, 0002, …, 2013, 2014, …, 9998, 9999 |   (8) |
|  %h |   Equivalent to %b. |   See %b. |   (0) |
|  %H |   Hour (24-hour clock) as a zero-padded decimal number. |   00, 01, …, 23 |   (9) |
|  %I |   Hour (12-hour clock) as a zero-padded decimal number. |   01, 02, …, 12 |   (9) |
|  %j |   Day of the year as a zero-padded decimal number. |   001, 002, …, 366 |   (9) |
|  %m |   Month as a zero-padded decimal number. |   01, 02, …, 12 |   (9) |
|  %M |   Minute as a zero-padded decimal number. |   00, 01, …, 59 |   (9) |

## strftime() and strptime() format codes (cont. 2)

|  Directive |   Meaning |   Example |   Notes |
|  %a |   Weekday as locale’s abbreviated name. |     Sun, Mon, …, Sat (en_US);  So, Mo, …, Sa (de_DE)   |   (1) |
|  %n |   The newline character ('\n'). For strptime(), zero or more whitespace. |   \n |   |
|  %p |   Locale’s equivalent of either AM or PM. |     AM, PM (en_US);  am, pm (de_DE)   |   (1), (3) |
|  %r |   Locale’s 12-hour clock time. |   12:00:00 AM |   (1), (0) |
|  %R |   Equivalent to %H:%M. |   10:01 |   |
|  %S |   Second as a zero-padded decimal number. |   00, 01, …, 59 |   (4), (9) |
|  %t |   The tab character ('\t'). For strptime(), zero or more whitespace. |   \t |   |
|  %T |   ISO 8601 time format, equivalent to %H:%M:%S. |   10:01:59 |   |
|  %u |   ISO 8601 weekday as a decimal number where 1 is Monday. |   1, 2, …, 7 |   |
|  %U |   Week number of the year (Sunday as the first day of the week) as a zero-padded decimal number. All days in a new year preceding the first Sunday are considered to be in week 0. |   00, 01, …, 53 |   (7), (9) |
|  %V |   ISO 8601 week as a decimal number with Monday as the first day of the week. Week 01 is the week containing Jan 4. |   01, 02, …, 53 |   (8), (9) |
|  %w |   Weekday as a decimal number, where 0 is Sunday and 6 is Saturday. |   0, 1, …, 6 |   |
|  %W |   Week number of the year (Monday as the first day of the week) as a zero-padded decimal number. All days in a new year preceding the first Monday are considered to be in week 0. |   00, 01, …, 53 |   (7), (9) |
|  %x |   Locale’s appropriate date representation. |     08/16/88 (None);  08/16/1988 (en_US);  16.08.1988 (de_DE)   |   (1) |
|  %X |   Locale’s appropriate time representation. |     21:30:00 (en_US);  21:30:00 (de_DE)   |   (1) |
|  %y |   Year without century as a zero-padded decimal number. |   00, 01, …, 99 |   (9) |
|  %Y |   Year with century as a decimal number. |   0001, 0002, …, 2013, 2014, …, 9998, 9999 |   (2) |
