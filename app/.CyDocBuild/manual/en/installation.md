---
id: installation
title: Installation and models
description: Prepare the runtime, engines and optional models.
section: Guide
order: 5
parent: overview
previous: overview#getting-started
next: guide-lisez-moi#demarrer
revision: 487e0f2bd4709cb7
---

## Start the application {#start}

Open `CyTools_AudioStudio.exe` on Windows. If the private runtime is missing, follow the installation steps in [Features and installation](doc:guide-readme). Launchers and engine requirements differ by application; do not assume that a copied source folder is a portable installation.

### Install and update with CyInstaller {#cyinstaller-releases}

Get the Windows setup or the Linux .run/.deb from [GitHub Releases](https://github.com/MrMybal/CyTools_AudioStudio/releases/latest). The complete portable ZIP contains its own updater and runs from a writable folder. Open **Updates** to use that copy’s local CyInstaller engine. It verifies GitHub downloads over HTTPS with SHA-256. The Debian package uses APT and keeps this Tool’s working data in the user’s XDG data directory. Use a separate directory for the first installation when replacing a release published before CyInstaller and keep an external backup of data.

## Engines and models {#models}

Procedural audio and installed engines have different requirements. Neural generation runs in backend-specific environments. Plugin support depends on the format and the installed host components; VST2 and ASIO are not provided.

Read the licence and source shown for each component before downloading. When access is restricted, open the official model page, obtain access with your account and authenticate locally. Do not paste credentials into generation settings.

## Storage {#storage}

Keep application data and model weights separate from the application files. Check the selected installation folder and available disk space before starting a large download. Changing a download-cache setting does not move existing models.

## Shared models with CyModelHub {#shared-models}

Install [CyModelHub](https://github.com/MrMybal/CyModelHub) separately to share
models on this computer. At startup the application registers the persistent models
it detects. A compatible, verified model can be used at its existing location.
Open **Options → Shared models** to see the last synchronization, review errors
or refresh the catalogue. Existing models remain usable when the Hub is unavailable.

Through CLI/MCP, use `model_hub_sync_status` to read the report, `model_hub_sync`
to refresh and `model_hub_check` to check a model's availability and integrity.
