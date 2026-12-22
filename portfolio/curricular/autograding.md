---
title: "Automated grading for Purdue First-Year Engineering"
description: "How I extended Purdue First-Year Engineering's Gradescope autograder for Excel, MATLAB, and Python and rebuilt its deployment checks."
---

I help maintain Purdue First-Year Engineering's shared autograding system, adding new assignment graders, more specific feedback messages, and deployment checks.

## What the grading system covers

Purdue First-Year Engineering grades assignments through Gradescope on a shared grading system. I extended that system and help maintain it, and it serves about 2,600 students each semester. Right now, the setup covers 27 assignments in ENGR 131. A colleague on the curriculum team and I built those assignment graders. Sixteen MATLAB assignments for ENGR 132 are also built and will start in Spring 2027, though no students have used those yet.

:::{figure}
```{mermaid}
flowchart TB
  A["Student submits assignment"] --> B["Separate container starts"] --> C["Assignment tests run"] --> D["Feedback and score return"]
```

Each submission runs in its own container on Gradescope's platform, where the test suite executes and returns a score with feedback.
:::

## Extending the generic-grader framework

The tests that run against student submissions come from generic-grader, an open-source Python framework written by John Cole with other contributors at Purdue. Their project provides the base test framework, and I maintain a fork of it for our courses. My additions in that fork cover grading for Excel workbooks and grading for MATLAB code. I also added checks for Python programming standards, such as naming and unused imports.

**[My generic-grader fork on GitHub](https://github.com/kpritche/generic-grader)**

**[Original generic-grader project](https://github.com/Purdue-EBEC/generic-grader)**

## Excel checks and student feedback

For Excel assignments, the grader checks values, formulas, data series, tables, and charts inside a workbook. It accepts different spellings of the same unit, and it can still find an answer when a student has inserted a row or column. A wrong answer in a workbook also needs a clear message, because a student has to know where a sheet failed and whether the problem came from their work or from the grader. I changed the messages so a student is told which cells failed, and is not blamed when the fault is in the grader.

## Deployment and course operations

Our deployment process used to let broken grading ship without raising an error. I rebuilt deployment so that broken grading stops the run with an error instead of being deployed. Late penalties are also now calculated from the deadline information that Gradescope provides. Outside of the grading and deployment code, I wrote the setup and authoring documentation that our teaching assistant team uses.
