# Forge

Extract archives, split large files and check SHA-256 checksums. Part of the [Mr-Aurevo-X Linux Flatpak Suite](../../README.md).

[![Latest release](https://img.shields.io/github/v/release/Mr-Aurevo-X/linux-flatpak-releases?style=flat-square&label=&color=e53935)](https://github.com/Mr-Aurevo-X/linux-flatpak-releases/releases)
[![License: GPL-3.0-or-later](https://img.shields.io/badge/license-GPL--3.0--or--later-blue?style=flat-square)](../../LICENSE)
![Platform: Linux (Flatpak)](https://img.shields.io/badge/platform-Linux%20%7C%20Flatpak-informational?style=flat-square)

## Features

- Extracts zip and tar archives (tar.gz, tar.xz, tar.bz2), with protection against paths that escape the destination folder.
- Splits a large file into numbered parts and joins them back, streaming (low memory use).
- Computes the SHA-256 of a file and compares it with an expected value.
- French and English interface, light and dark themes.

## Install (Flatpak only)

Download `io.github.mraurevox.forge.flatpak` from [linux-flatpak-releases](https://github.com/Mr-Aurevo-X/linux-flatpak-releases/releases), check it against the SHA-256 published with the release, then:

```bash
flatpak install --user -y flathub org.gnome.Platform//51
flatpak install --user -y ./io.github.mraurevox.forge.flatpak
flatpak run io.github.mraurevox.forge
```

Build from source: see [Build from source](../../README.md#build-from-source) (`apps/forge/io.github.mraurevox.forge.json`).

## Privacy

- No telemetry, no account, no analytics.
- No network access at startup. **Check for updates** sends one anonymous request to `api.github.com` (public releases list), only when you click it or if you turn on **Settings → Check for updates on startup** (off by default).
- Settings and data stay on this computer, under `~/.var/app/io.github.mraurevox.forge/`.

Details: [PRIVACY.md](../../PRIVACY.md).

## License

GPL-3.0-or-later, see [LICENSE](../../LICENSE). Provided as is, without warranty of any kind.
