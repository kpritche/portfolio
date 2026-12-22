---
title: "Live sound, networks, and control"
description: "Live sound mixing, Dante and UniFi networks, Bitfocus Companion control, scheduled power-up, and YouTube stream monitoring by Kory Pritchett."
---

I mix live sound and build the network, control setups, and software tools behind each service.

## Mixing and audio networks

I mix live sound on an Allen & Heath SQ console, and sometimes on a Qu. On those consoles, I set up groups and saved scenes so that volunteers can run a service. Audio moves between the devices over Dante, and my work on the network side is building the UniFi networks that carry that audio. On those networks, I keep the audio, control, and management traffic separate from one another.

## One-button control

Control runs on Bitfocus Companion, an open-source control tool, and my part there is setting up the configuration so that one labeled button can run several steps, such as showing a slide, recalling a console scene, and changing the lights.

## Powering up equipment in order

A Python service I wrote turns on the church's audio and video network equipment before each service, on a schedule that it reads from Planning Center. The equipment powers on in groups, and each group has to come online before the next group starts. Shutdown runs through those same groups in reverse order. If any group fails, the service sends one alert. The service was first used live in September 2026, and it has 515 automated tests.

## Watching the livestream

During services, a job that I wrote checks the health of the YouTube stream. That job waits for several bad readings in a row before it emails one alert, and it sends another email alert when the stream recovers.
