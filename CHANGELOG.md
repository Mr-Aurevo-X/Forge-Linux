# Changelog — Forge

## 1.2.1 — 2026-12-27

- Settings: changing page or language no longer overwrites what a page has just saved.
- The Steam status message follows the interface language.
- Update check: keeps working after the repository moves from `Mr-Aurevo-X` to `MrAurevo`. Only links to this app's own releases under these two owners are accepted.
- The title bar shows the app name and its version. The author is displayed as Mr-Aurevo.
- The update button uses an icon that every theme has.

## 1.2.0 — 2026-12-13

First release from the standalone `Forge-Linux` repository.

- New app icon (SVG, with 128/256/512 px PNG).
- Sidebar: rows are always repainted (avoids drawing trails with GTK 4.24 GPU renderers).
- README: the app is marked as beta.
- SHA-256 comparison accepts pasted `sha256sum` lines; large files are streamed (extract, split, join).
- The update check (manual, or at startup if you turn it on; off by default) now looks at the
  releases of `Mr-Aurevo-X/Forge-Linux`.
- GNOME 51 runtime. Licensed GPL-3.0-or-later; privacy, security and terms documents added.

## 1.1.1

Part of the former `linux-flatpak-suite` monorepo (not released separately).
