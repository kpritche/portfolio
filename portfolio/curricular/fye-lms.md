---
title: "FYE LMS: First-Year Engineering Platform in Progress"
description: "In-progress LMS prototype by Kory Pritchett that puts first-year engineering lessons, Python and Excel grading, and feedback on one page."
---

FYE LMS is a prototype web platform I am building for first-year engineering coursework.

## Coursework and Feedback on One Page

In the live ENGR 131 course today, students use three separate places to complete their coursework. They read the course on one site, turn in their files on Gradescope, and check their grades in Brightspace. Here, those three steps happen in one view. A student reads a course page, submits Python or Excel work directly on that same page, and sees the grading feedback appear right there.

:::{figure} ../docs/fye-lms-course-map.png
:alt: ENGR 131 map with Professional Development, Excel, AI, and Python progress bars, plus Linear Regression open to Pre-Class, In-Class, and Assignments submission marks.
:width: 100%

The ENGR 131 course map tracks progress by part and marks submitted Pre-Class, In-Class, and Assignments work in Linear Regression.
:::

:::{figure}
```{mermaid}
flowchart TB
  A["Student reads course page"] --> B["Submits on the same page"] --> C["Sandbox grades the work"] --> D["Feedback appears on the page"] --> E["Grades export to Brightspace"]
```

From reading to grade export, student work and automated feedback stay on the course page before scores move to Brightspace.
:::

## What Works Today

The application imports all 126 pages of the full ENGR 131 course from the same source that the live course uses. Incoming submissions are graded inside a sandbox using generic-grader, an open-source grading framework by John Cole that the live course uses; I maintain a fork of it and build the LMS around it. On the teaching side, course staff can view grades organized by section and export a file formatted for Brightspace to import. Section permissions are enforced as well, so teaching assistants see only their own sections.

:::{figure} ../docs/fye-lms-feedback.png
:alt: Autograder feedback view for a Python submission with three of four tests passed, one failed, and a score of 3.5 out of 5.
:width: 471px

Autograder feedback on a Python submission shows three passing tests, one failed test, and a 3.5 out of 5 score.
:::

:::{figure} ../docs/fye-lms-gradebook.png
:alt: Staff gradebook table showing two test students in two sections, scores by assignment, a section filter, and Brightspace and CSV export buttons.
:width: 100%

The staff gradebook filters sections and exports to Brightspace or CSV, and all student names and grades are made up.
:::

## Building with AI Coding Agents

The system is written in TypeScript and runs on Bun. I started the project in September 2026, and the codebase has grown to more than 2,000 commits. I direct AI coding agents in Claude Code, and those agents write most of the code. My job during the build is directing that work, reviewing the code they write, and testing what they produce.

## Current Status and Limits

No real students use this platform yet, and all activity on it comes from test users only. A private preview currently runs behind a password. This build is my own project rather than an official university system, and Purdue has not adopted or sponsored it.
