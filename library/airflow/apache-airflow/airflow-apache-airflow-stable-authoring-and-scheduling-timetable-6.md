---
title: "Timetables: Differences between the cron and delta data interval timetables"
category: apache-airflow
audience: agent
tags: ["airflow"]
source_url: https://airflow.apache.org/docs/apache-airflow/stable/authoring-and-scheduling/timetable.html
last_reviewed: 2026-11-25
verified_against: "airflow.apache.org stable Needs verification 2026-11-25"
task: "Use Timetables: Differences between the cron and delta data interval timetables."
relates_to:
  - by-subject/airflow/apache-airflow/airflow-apache-airflow-stable-authoring-and-scheduling-timetable.md
  - by-subject/airflow/apache-airflow/airflow-apache-airflow-stable-authoring-and-scheduling-timetable-5.md
---

# Timetables

> Source: https://airflow.apache.org/docs/apache-airflow/stable/authoring-and-scheduling/timetable.html · Verified against: airflow.apache.org stable Needs verification 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use Timetables: Differences between the cron and delta data interval timetables.

## Differences between the cron and delta data interval timetables

Choosing between DeltaDataIntervalTimetable and CronDataIntervalTimetable depends on your use case. If you enable a Dag at 01:05 on February 1st, the following table summarizes the Dag runs created and the data interval that they cover, depending on 3 arguments: schedule, start_date and catchup.

|  schedule |   start_date |   catchup |   Intervals covered |   Remarks |
|  */30 * * * * |   year-02-01 |   True |
-  00:00 - 00:30
-  00:30 - 01:00   |   Same behavior as using the timedelta object. |
|  */30 * * * * |   year-02-01 |   False |
-  00:30 - 01:00   |   |
|  */30 * * * * |   year-02-01 00:10 |   True |
-  00:30 - 01:00   |   Interval 00:00 - 00:30 is not after the start date, and so is skipped. |
|  */30 * * * * |   year-02-01 00:10 |   False |
-  00:30 - 01:00   |   Whatever the start date, the data intervals are aligned with hour/day/etc. boundaries. |
|  datetime.timedelta(minutes=30) |   year-02-01 |   True |
-  00:00 - 00:30
-  00:30 - 01:00   |   Same behavior as using the cron expression. |
|  datetime.timedelta(minutes=30) |   year-02-01 |   False |
-  00:35 - 01:05   |   Interval is not aligned with start date but with the current time. |
|  datetime.timedelta(minutes=30) |   year-02-01 00:10 |   True |
-  00:10 - 00:40   |   Interval is aligned with start date. Next one will be triggered in 5 minutes covering 00:40 - 01:10. |
|  datetime.timedelta(minutes=30) |   year-02-01 00:10 |   False |
-  00:35 - 01:05   |   Interval is aligned with current time. Next run will be triggered in 30 minutes. |
