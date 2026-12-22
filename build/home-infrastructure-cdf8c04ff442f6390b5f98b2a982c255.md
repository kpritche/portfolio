---
title: "Home servers and network automation"
description: "How I run my home servers, automate outage recovery and battery shutdowns, and host family photos."
---

My home setup hosts services for my family, restarts the modem after an internet outage, and shuts the servers down in a power cut.

## Recovering from an internet outage

After a 12-hour internet outage, I built a watchdog in TypeScript. The watchdog checks the internet connection three different ways. Home Assistant controls the smart plug on the modem, while my code confirms the outage, triggers the restart, and sends an alert. I designed that logic so it never leaves the modem switched off.

:::{figure}
```{mermaid}
flowchart TB
  A["Connection checks fail"] --> B["Watchdog confirms outage"] --> C["Smart plug restarts modem"] --> D["Connection returns"]
```

The automated sequence verifies a lost connection before cycling power to bring the modem back online.
:::

## Shutting down safely in power cuts

The servers sit on a battery backup so a power cut does not drop them abruptly. When the power goes out, my setup shuts the servers down safely in a set order rather than all at once. The servers holding data always shut down first, before the rest of the machines turn off.

## Family photo server and frames

For family photos, I run a server hosting Immich, an open-source photo app. Immich provides the photo software, and I set up the server so relatives can reach it on the web without an account. I also turned Amazon Fire tablets into single-purpose picture frames for relatives' homes. I made the first wooden frames myself, and then I had the finished wooden frames built.

## What the servers run on

The servers run Proxmox, and I host services on them in Linux containers and Docker. UniFi runs the network, which I split into separate segments, and Tailscale provides the remote access I use to reach it. Automated backups run on a set schedule and save to network storage.
