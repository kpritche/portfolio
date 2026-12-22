---
title: "Church IT and weekly tools"
description: "Church IT and AV operations, plus Python bulletin and slide generation, a Planning Center calendar, and an AV manual."
---

My work at the church pairs daily technology operations with software and documentation for services, events, and volunteers.

## Bulletins and service slides

Preparing the printed bulletin and the ProPresenter slides used to take four to five hours every week. I wrote a Python tool that pulls the service plan from Planning Center and makes both, cutting the job to under 15 minutes. The slides it produces are native ProPresenter files. I did not work out that file format myself; a developer known as greyshirtguy published open-source definitions of it, and I built my Planning Center integration and slide generator on top of those definitions. For email announcements, an AI model running through Ollama on the church's own server shortens the text for slides, replacing a paid cloud service.

**[greyshirtguy's ProPresenter format definitions](https://github.com/greyshirtguy/ProPresenter7-Proto)**

## Website calendar

The church website's calendar is fed by Planning Center, so staff edit events in one place. Twice an hour, a GitHub Action I set up reads Planning Center and publishes a feed, and one block of code I wrote on the website draws the calendar from that feed. Visitors can filter the events and subscribe to the calendar. No server at the church is involved. If updates stop, the page keeps displaying the last copy and shows a notice after three days. I made the code public.

**[View the live calendar](https://www.fumcwl.org/calendar)**

**[Calendar code on GitHub](https://github.com/kpritche/fumcwl-calendar)**

## AV operations manual

For the volunteer AV team, I built an operations manual website with step-by-step procedures covering four stations. To create the content, I recorded myself walking through each station, wrote the procedures from those recordings, and illustrated the steps with 46 photos. The site also includes reference pages and an inventory of 52 devices.

## Day-to-day IT

Alongside those projects, I run all IT for the church. That work covers Microsoft 365, the church network, setup and updates for its devices, and the livestream and AV systems.
