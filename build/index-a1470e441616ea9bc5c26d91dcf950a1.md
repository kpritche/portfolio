---
title: "Technical curriculum and course systems for 2,600 Purdue engineering students"
description: "Portfolio of Kory Pritchett: technical curriculum and autograding for 2,600 Purdue engineering students, an FYE LMS in progress, church IT, and AV."
---

:::{aside}
```{image} docs/kp_headshot.jpg
:alt: Kory Pritchett
:width: 250px
```
:::

In First-Year Engineering at Purdue, about 2,600 students use our materials each semester. Some of those students arrive with AP Computer Science and others have never written a line of code, so the same materials have to work for both. I build the technical curriculum. I also build the systems that deliver and grade it.

ENGR 131 used to have separate materials in each section, so every fix was made more than once. I proposed moving it to one version-controlled course and led the technical build. A curriculum team and I wrote the content, and it shipped for Fall 2026. Twenty-seven of its assignments are graded automatically. I extended that system to handle MATLAB and Excel as well as Python. I am currently building a first-year engineering LMS.

Outside Purdue, I run my own servers at home. I also handle IT, livestream, and AV for a church.

The projects below cover my Purdue courses, the grading and LMS systems, and my church and home server work.

## Purdue Curriculum and Course Systems

### Rebuilding ENGR 131 as One Version-Controlled Course

The course runs on GitHub, Codespaces, and Jupyter Book, and GitHub Actions builds and tests the site for every proposed change. Its five parts are professional development, Excel, AI, Python, and a team design project.

[ENGR 131 Course](curricular/engr-131.md) · [Live ENGR 131 course site](https://purdue-fye.github.io/engr-13100-2026-fall/intro.html)

### Autograding Python, MATLAB, and Excel for 2,600 Students

Our shared Gradescope system grades Python, MATLAB, and Excel, and deployments previously could ship broken grading without an error. I added MATLAB and Excel, rebuilt deployment to stop with an error on failure, and help maintain the system for about 2,600 students a semester. Each submission runs in its own container. It currently runs 27 ENGR 131 assignments. Sixteen ENGR 132 assignments are built for Spring 2027, though no students have used them yet.

[Autograding](curricular/autograding.md)

### A First-Year Engineering LMS, Currently in Progress

In September 2026, I started building a single learning platform for first-year engineering that handles course content, grading, and Brightspace grade exports together. I direct AI coding agents that write most of the code, and I review and test it myself. The platform is in progress, with test users only right now. It already imports the full ENGR 131 course, grades Python and Excel submissions, and exports grades in a file Brightspace can import.

[FYE LMS](curricular/fye-lms.md)

## Church IT, Home Servers, and AV

Away from Purdue, I do similar systems and tooling work in other settings.

::::{grid} 1 1 2 2
:::{card} Church IT and Service Automation
Weekly printed bulletins and slides took 4 to 5 hours at the church where I run all IT. I wrote a tool that pulls the plan from Planning Center and makes both the bulletins and native ProPresenter slides in under 15 minutes. It builds on greyshirtguy's open-source work on the ProPresenter file format. I also wrote a four-station operations manual for AV volunteers.

[Church Technology](beyond/church-technology.md)
:::
:::{card} Planning Center website calendar
I connected the church website to Planning Center so staff edit events in one place. Twice an hour a GitHub Action publishes the feed, and one block of site code draws a filterable, subscribable calendar.

[View the live calendar](https://www.fumcwl.org/calendar) · [Calendar code on GitHub](https://github.com/kpritche/fumcwl-calendar)
:::
:::{card} Home Servers and Network Watchdog
After a 12-hour internet outage, I built a watchdog that detects a lost connection and restarts my modem. I run several servers at home, with battery backup configured to shut them down in order. One is a photo server for my family that feeds picture frames I made from cheap tablets.

[Infrastructure](beyond/home-infrastructure.md)
:::
:::{card} Live Sound and Production Networks
Live production setups bring together separate audio consoles, gear networks, and multi-step tasks. I build UniFi networks for production gear, work with Dante audio networks, and mix live sound on Allen & Heath SQ and Qu consoles. I also set up Bitfocus Companion so one button runs several steps.

[Live Production](beyond/live-production.md)
:::
::::

## Background and Teaching

I earned a B.S. in Physics from Purdue in 2015 and an M.A. in Science Education from Ball State in 2017. From 2017 to 2021, I taught grades 7-12 math and led my department's move to Canvas. I received the Purdue Bravo Award in 2021 and 2026, and I completed the Google AI Professional Certificate in June 2026.

[Course Design](curricular/course-design.md)

## Get in Touch

If you have questions about any of these projects or want to talk through similar work, reach out to me on LinkedIn.

- [Resume Download](docs/kp_resume.pdf)
- [LinkedIn](https://www.linkedin.com/in/kory-pritchett-185772142)
- [GitHub](https://github.com/kpritche)
