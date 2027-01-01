# IMDbPlus

## Original project

- Original repository: https://github.com/RoChess/IMDbPlus
- Original author(s): RoChess
- Licence: GNU General Public License v3.0 (see LICENSE).
- This repository is an unofficial MediaPortal 1.39 port maintained by the
  Mediaportal-Plugin-Team. All credit for the original work remains with its authors.

IMDb+ scraper for MediaPortal 1.39 / Moving Pictures (x86 + x64)

Ported to **MediaPortal 1.39** and built for **x86 and x64**. The plugin assembly
is AnyCPU, so the same DLL runs in both clients.

## Installation

Ready-made package: `dist/IMDBPlus-v2.1.0.584.mpe1` - install it from MediaPortal Configuration via
*Extensions -> File -> Install package*.

The package ships only the plugin DLL, language files, scraper configuration
and extension settings. `IMDb+.xml`, `DialogMultiSelect.xml` and their media are
owned by the MediaPortal 1.39 skin packages.

Do not use the online catalogue tile for this plugin: it still offers the old
upstream build, which is not MediaPortal 1.39 compatible.

## Building

Requirements: Visual Studio Build Tools (MSBuild) and a MediaPortal 1.39
installation (use the x64 program folder for the 64-bit client, the x86
installation path for the 32-bit client).

```
msbuild IMDb+/IMDb+.csproj /t:Rebuild /p:Configuration=Release /p:Platform=AnyCPU ^
  /p:MediaPortalInstallPath="C:\Program Files\Team MediaPortal\MediaPortal\"
```

## Status

* builds against MediaPortal 1.39 (Release) with 0 errors
* loads in both the x86 and the x64 MediaPortal 1.39 test client
* package validated structurally and installed headless via MpeCore
* 2.1.0.582: wrap scheduled update check; include Titan skin in package
* 2.1.0.584: drop all `%Skin%` payload (per-skin layouts and media are owned by
  the maintained MediaPortal 1.39 skin packages); package keeps 46 payload files

Origin and licence: see `NOTICE.md`.

<!-- final-verification-screenshots -->
## Screenshots

Curated fullscreen screenshots from the MediaPortal 1.39 end-to-end verification (IMDbPlus, x64, 1920x1080, seeded test data):

| Skin | View | Screenshot |
| --- | --- | --- |
| Apollo | Interaction state | ![IMDbPlus - Apollo - Interaction state](docs/screenshots/x64-Apollo-interact-02.png) |
| Apollo | Main window | ![IMDbPlus - Apollo - Main window](docs/screenshots/x64-Apollo-main-01.png) |
| Ares | Interaction state | ![IMDbPlus - Ares - Interaction state](docs/screenshots/x64-Ares-interact-02.png) |
| Ares | Main window | ![IMDbPlus - Ares - Main window](docs/screenshots/x64-Ares-main-01.png) |
