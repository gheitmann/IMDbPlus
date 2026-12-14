# IMDbPlus

IMDb+ Scraper fuer MediaPortal 1.39 / Moving Pictures (x86 + x64)

Portierung auf **MediaPortal 1.39**, gebaut fuer **x86 und x64**. Die
Plugin-DLL ist AnyCPU und laeuft in beiden Clients.

## Installation

Fertiges Paket: `dist/IMDBPlus-v2.1.0.581.mpe1` — in der MediaPortal Configuration unter
*Extensions → Datei → Paket installieren* auswaehlen.

## Build

Voraussetzungen: Visual Studio Build Tools (MSBuild) und die installierte
MediaPortal-1.39 (`C:\Program Files\Team MediaPortal\MediaPortal` bzw. die
x86-Installation).

```
msbuild IMDb+/IMDb+.csproj /t:Rebuild /p:Configuration=Release /p:Platform=AnyCPU ^
  /p:MediaPortalInstallPath="C:\Program Files\Team MediaPortal\MediaPortal\"
```

Die Referenzen im Projekt zeigen auf die 1.39-Assemblies; fuer den x86-Client
denselben Befehl mit dem x86-Installationspfad.

## Stand

* gebaut gegen 1.39 (Release), 0 Fehler
* im portablen 1.39-Testclient (x86 und x64) geladen
* Paket strukturell geprueft und headless installiert

Herkunft und Lizenz: siehe `NOTICE.md`.
