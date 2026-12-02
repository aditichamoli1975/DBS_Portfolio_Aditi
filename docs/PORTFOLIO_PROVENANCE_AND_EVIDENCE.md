# Where the portfolio work comes from

This portfolio brings together the work for my HSBI Databases course. Not every part started from a blank page: the course provides its own structure, examples and exercises, and I have also used existing portfolio material as a reference while organising my work. I want to be clear about those sources and about which parts I have personally checked.

## Course material and references

- The module order and assessment requirements come from the [official course module index](https://github.com/iotempire/iotempire-teaching/tree/main/full-classes/hsbi-databases-10d/modules) and [syllabus](https://github.com/iotempire/iotempire-teaching/blob/main/full-classes/hsbi-databases-10d/syllabus.md).
- This repository was created from the [IoT Empire portfolio template](https://github.com/iotempire/iot-portfolio-template). The template provides a starting structure; it is not work that I created myself.
- The exercises use course scenarios and datasets, including campus telemetry, maintenance data, sales queries and storage-engine comparisons. These are learning examples, not production systems or data I collected from a real campus or factory.
- I used Sevim's portfolio as a structural reference when organising the Module 1 README. That reference should not be confused with proof that every part of this portfolio is independently designed. Where I have reused wording, code or other material from a source, I need to identify that source rather than present it as my own.
- My portfolio work includes the module-specific setup and explanations, course-alignment notes, reproducibility checks, evidence records, tests and scripts that are present in this repository. A file being present does not automatically mean I wrote every line from scratch or personally ran it.

## What I can claim as evidence

I distinguish between four things:

1. **Included in the repository:** a script, schema, query, diagram or document is present.
2. **Run by me:** I ran it in my own environment and can give the command and software versions.
3. **Evidence saved:** I kept the actual output, screenshot, query plan or measurement from that run.
4. **Understood and reflected on:** I can explain what I did, why I did it, what happened and what I would change.

A source file alone only supports the first point. GitHub Actions results show that the checked-in work ran in the GitHub-hosted environment; they do not prove that I ran it on my Windows computer or took part in a class activity.

Some output files contain earlier or reference results. I should rerun the relevant scripts before using those values as current measurements. I should only describe AI prompts, SQL Island progress, pod discussions, instructor feedback, measurements, interviews or individual contributions that actually happened. If I cannot remember or verify a detail, I should say that instead of guessing.

## Why the examples use different datasets

The first module uses synthetic campus sensor readings so I can practise creating a database, loading data and querying it. Later modules use maintenance data because the relationships between machines, technicians, jobs and parts are useful for studying keys, data quality and normalization. WeatherSense is a separate final project. These examples serve different exercises; they are not claims about one real organisation.

## Git history

The repository was created from a course portfolio template, and its Git history records changes made in this repository. That history is useful for seeing how the files changed here, but it does not by itself establish who originally wrote every piece of content or prove that every file was created from scratch for this repository. I will keep the history intact and use source notes and accurate descriptions to explain the work.