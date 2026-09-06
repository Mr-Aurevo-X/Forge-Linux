# SPDX-License-Identifier: GPL-3.0-or-later

from __future__ import annotations

import tarfile
import zipfile
from pathlib import Path

SUPPORTED_SUFFIXES = (
    ".zip",
    ".tar",
    ".tar.gz",
    ".tgz",
    ".tar.xz",
    ".txz",
)


def is_supported_archive(path: Path) -> bool:
    name = path.name.lower()
    return any(name.endswith(suffix) for suffix in SUPPORTED_SUFFIXES)


def extract_archive(archive: Path, destination: Path) -> None:
    destination.mkdir(parents=True, exist_ok=True)
    name = archive.name.lower()

    if name.endswith(".zip"):
        with zipfile.ZipFile(archive) as archive_file:
            archive_file.extractall(destination)
        return

    if name.endswith((".tar", ".tar.gz", ".tgz", ".tar.xz", ".txz")):
        with tarfile.open(archive) as archive_file:
            archive_file.extractall(destination)
        return

    raise ValueError(f"Unsupported archive: {archive.name}")
