---
title: "ENGR 131: Transforming Ideas to Innovation I"
description: "How I led the technical build to move Purdue's 20+ sections of ENGR 131 into one version-controlled course on GitHub, Jupyter Book, and Gradescope."
---

I led the technical build to move Purdue's 20+ sections of ENGR 131 into one version-controlled course on GitHub, Codespaces, and Jupyter Book for Fall 2026.

**[Live ENGR 131 course site](https://purdue-fye.github.io/engr-13100-2026-fall/intro.html)**

## Separate materials across 20+ sections

ENGR 131, Transforming Ideas to Innovation I, is a first-year engineering course at Purdue with more than 20 sections. The course has five parts: professional development, Excel, AI, Python, and a semester-long team design project. Students enter the course ranging from no programming at all to AP Computer Science.

Before Fall 2026, each of those sections kept its own separate course materials. Whenever something in the materials needed to be fixed, that same change had to be repeated across sections rather than made once in a shared place.

## Building one version-controlled course

I proposed moving ENGR 131 to a single version-controlled course on GitHub, Codespaces, and Jupyter Book, building on an earlier framework from ENGR 133. I led the technical build so all sections could run from one repository instead of maintaining separate copies.

Course pages are written in MyST Markdown, and 27 assignments are graded automatically in Gradescope. We built the platform at the same time the course content was still being developed, and it shipped for Fall 2026.

## How changes reach students

Writing and converting content for the course is manual. An author writes or edits the MyST Markdown pages by hand and pushes the changes to GitHub. Once content is pushed, GitHub Actions builds and publishes the Jupyter Book course site automatically.

The Gradescope autograders for the course's automatically graded assignments pull their tests from that same repository. When someone corrects a test, the fix goes live as soon as it is merged.

:::{figure}
```{mermaid}
flowchart TB
  A["Author edits MyST page"] --> B["Change reviewed and pushed"]
  B --> C["GitHub Actions builds site"] --> D["Course site updates"]
  B --> E["Autograder uses new tests"]
```

Course pages and Gradescope autograder tests share one GitHub repository, so pushed and merged updates build the live site and update grading tests automatically.
:::

## Keeping authors on one style guide

Several people write pages for ENGR 131, and we were writing across the five parts of the course while the platform itself was still under construction. With multiple authors editing MyST Markdown by hand, I wrote a tool that checks course pages against a single style guide so pages stay consistent across authors. That checker has 62 tests of its own.

## My role and the team's

For ENGR 131, I proposed moving the course into one version-controlled setup, led the technical build, and wrote the style-guide checker. I also look after our organization's repositories.

The course content was a shared effort across the curriculum team, with me writing alongside the other authors as we put together all five parts of the course for Fall 2026.
