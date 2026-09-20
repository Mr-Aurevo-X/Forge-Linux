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


def _safe_destination(base: Path, member: str) -> Path:
    target = (base / member).resolve()
    base_resolved = base.resolve()
    if not str(target).startswith(f"{base_resolved}/") and target != base_resolved:
        raise ValueError(f"Unsafe archive path: {member}")
    return target


def extract_archive(archive: Path, destination: Path) -> None:
    destination.mkdir(parents=True, exist_ok=True)
    name = archive.name.lower()

    if name.endswith(".zip"):
        with zipfile.ZipFile(archive) as archive_file:
            for member in archive_file.namelist():
                info = archive_file.getinfo(member)
                target = _safe_destination(destination, member)
                if member.endswith("/"):
                    target.mkdir(parents=True, exist_ok=True)
                else:
                    target.parent.mkdir(parents=True, exist_ok=True)
                    with archive_file.open(member) as src, target.open("wb") as dst:
                        dst.write(src.read())
        return

    if name.endswith((".tar", ".tar.gz", ".tgz", ".tar.xz", ".txz")):
        with tarfile.open(archive) as archive_file:
            for member in archive_file.getmembers():
                if member.name.startswith("/") or ".." in Path(member.name).parts:
                    raise ValueError(f"Unsafe archive path: {member.name}")
                archive_file.extract(member, destination, filter="data")
        return

    raise ValueError(f"Unsupported archive: {archive.name}")
