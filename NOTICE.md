# Herkunft und Lizenz

Dieses Repository enthaelt einen Port fuer **MediaPortal 1.39** (x86 und x64).

* **Original:** siehe NOTICE
* **Lizenz des Originals:**  GNU GENERAL PUBLIC LICENSE Version 3, 29 June 2007 Copyright (C) 2007 Free Software Foundation, Inc. <https://fsf.org/>
* **Aenderungen hier:** Ziel-Framework auf .NET 4.7.2, Referenzen auf die
  1.39-Assemblies, Entfernen nicht mehr vorhandener Referenzen
  (`WindowPlugins`, `Microsoft.DirectX*`), Ersetzen von SVN-Platzhaltern
  (`$WCREV$`) in `AssemblyInfo.cs`, Abschalten der Build-Events, die eine
  SVN-/ILMerge-Kette voraussetzen.
* Der Originalcode steht unter der oben genannten Lizenz; diese Aenderungen
  werden unter derselben Lizenz weitergegeben.
