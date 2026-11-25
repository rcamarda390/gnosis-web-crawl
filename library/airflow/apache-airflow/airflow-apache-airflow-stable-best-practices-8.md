---
title: "Best Practices: Reducing Dag complexity"
category: apache-airflow
audience: agent
tags: ["airflow"]
source_url: https://airflow.apache.org/docs/apache-airflow/stable/best-practices.html
last_reviewed: 2026-11-25
verified_against: "airflow.apache.org stable Needs verification 2026-11-25"
task: "Use Best Practices: Reducing Dag complexity."
relates_to:
  - by-subject/airflow/apache-airflow/airflow-apache-airflow-stable-best-practices.md
  - by-subject/airflow/apache-airflow/airflow-apache-airflow-stable-best-practices-7.md
  - by-subject/airflow/apache-airflow/airflow-apache-airflow-stable-best-practices-9.md
---

# Best Practices

> Source: https://airflow.apache.org/docs/apache-airflow/stable/best-practices.html · Verified against: airflow.apache.org stable Needs verification 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use Best Practices: Reducing Dag complexity.

## Reducing Dag complexity

While Airflow is good in handling a lot of Dags with a lot of task and dependencies between them, when you have many complex Dags, their complexity might impact performance of scheduling. One of the ways to keep your Airflow instance performant and well utilized, you should strive to simplify and optimize your Dags whenever possible - you have to remember that Dag parsing process and creation is just executing Python code and it’s up to you to make it as performant as possible. There are no magic recipes for making your Dag “less complex” - since this is a Python code, it’s the Dag writer who controls the complexity of their code.

## Reducing Dag complexity (cont. 1)

There are no “metrics” for Dag complexity, especially, there are no metrics that can tell you whether your Dag is “simple enough”. However, as with any Python code, you can definitely tell that your Dag code is “simpler” or “faster” when it is optimized. If you want to optimize your Dags there are the following actions you can take:
- Make your Dag load faster. This is a single improvement advice that might be implemented in various ways but this is the one that has biggest impact on scheduler’s performance. Whenever you have a chance to make your Dag load faster - go for it, if your goal is to improve performance. Look at the Top level Python Code to get some tips of how you can do it. Also see at Dag Loader Test on how to asses your Dag loading time.
- Make your Dag generate simpler structure. Every task dependency adds additional processing overhead for scheduling and execution. The Dag that has simple linear structure A -> B -> C will experience less delays in task scheduling than Dag that has a deeply nested tree structure with exponentially growing number of depending tasks for example. If you can make your Dags more linear - where at single point in execution there are as few potential candidates to run among the tasks, this will likely improve overall scheduling performance.
- Make smaller number of Dags per file. While Airflow 2 is optimized for the case of having multiple Dags in one file, there are some parts of the system that make it sometimes less performant, or introduce more delays than having those Dags split among many files. Just the fact that one file can only be parsed by one FileProcessor, makes it less scalable for example. If you have many Dags generated from one file, consider splitting them if you observe it takes a long time to reflect changes in your Dag files in the UI of Airflow.

## Reducing Dag complexity (cont. 2)

- Write efficient Python code. A balance must be struck between fewer Dags per file, as stated above, and writing less code overall. Creating the Python files that describe Dags should follow best programming practices and not be treated like configurations. If your Dags share similar code you should not copy them over and over again to a large number of nearly identical source files, as this will cause a number of unnecessary repeated imports of the same resources. Rather, you should aim to minimize repeated code across all of your Dags so that the application can run efficiently and can be easily debugged. See Dynamic Dag Generation on how to create multiple Dags with similar code.

## Testing a Dag

Airflow users should treat Dags as production level code, and Dags should have various associated tests to ensure that they produce expected results. You can write a wide variety of tests for a Dag. Let’s take a look at some of them.
