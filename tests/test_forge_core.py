# SPDX-License-Identifier: GPL-3.0-or-later
from __future__ import annotations

import hashlib
import io
import tarfile
import zipfile
from pathlib import Path

import pytest

from core.extractor import extract_archive
from core.hasher import digest_matches, normalize_expected, sha256_file, verify_file
from suite_common.file_split import join_files, split_file

# echo -n "abc" | sha256sum
ABC_SHA256 = "ba7816bf8f01cfea414140de5dae2223b00361a396177a9cb410ff61f20015ad"


def test_sha256_known_vector(tmp_path: Path) -> None:
    f = tmp_path / "abc.txt"
    f.write_bytes(b"abc")
    assert sha256_file(f) == ABC_SHA256


def test_sha256_multi_chunk_matches_hashlib(tmp_path: Path) -> None:
    data = bytes(range(256)) * 9000
    f = tmp_path / "big.bin"
    f.write_bytes(data)
    assert sha256_file(f, chunk_size=4096) == hashlib.sha256(data).hexdigest()


@pytest.mark.parametrize(
    "expected",
    [
        ABC_SHA256,
        ABC_SHA256.upper(),
        f"sha256:{ABC_SHA256}",
        f"  {ABC_SHA256}  abc.txt\n",  # sha256sum output line
    ],
)
def test_verify_accepts_common_formats(tmp_path: Path, expected: str) -> None:
    f = tmp_path / "abc.txt"
    f.write_bytes(b"abc")
    assert verify_file(f, expected)


def test_verify_detects_single_byte_change(tmp_path: Path) -> None:
    f = tmp_path / "abc.txt"
    f.write_bytes(b"abd")
    assert not verify_file(f, ABC_SHA256)
    assert not digest_matches(sha256_file(f), ABC_SHA256)


@pytest.mark.parametrize("bad", ["", "xyz", ABC_SHA256[:-1], ABC_SHA256 + "0", "md5:abc"])
def test_verify_rejects_malformed_expected(bad: str) -> None:
    with pytest.raises(ValueError):
        normalize_expected(bad)


def test_split_join_roundtrip_preserves_hash(tmp_path: Path) -> None:
    data = bytes(range(256)) * 1000 + b"tail"
    src = tmp_path / "game.iso"
    src.write_bytes(data)
    parts = split_file(src, tmp_path / "parts", chunk_size=10_000)
    assert len(parts) == (len(data) + 9_999) // 10_000
    assert all(p.stat().st_size == 10_000 for p in parts[:-1])
    out = tmp_path / "joined.iso"
    join_files(list(reversed(parts)), out)
    assert sha256_file(out) == sha256_file(src)


def test_join_orders_parts_numerically(tmp_path: Path) -> None:
    parts = []
    for index in (999, 1000, 2):
        part = tmp_path / f"f.bin.part{index:03d}"
        part.write_bytes(str(index).encode() + b",")
        parts.append(part)
    out = tmp_path / "out.bin"
    join_files(parts, out)
    assert out.read_bytes() == b"2,999,1000,"


def test_extract_zip_and_tar(tmp_path: Path) -> None:
    zpath = tmp_path / "a.zip"
    with zipfile.ZipFile(zpath, "w") as zf:
        zf.writestr("dir/file.txt", "zip")
    extract_archive(zpath, tmp_path / "z")
    assert (tmp_path / "z" / "dir" / "file.txt").read_text() == "zip"

    tpath = tmp_path / "a.tar.gz"
    with tarfile.open(tpath, "w:gz") as tf:
        info = tarfile.TarInfo("dir/file.txt")
        payload = b"tar"
        info.size = len(payload)
        tf.addfile(info, io.BytesIO(payload))
    extract_archive(tpath, tmp_path / "t")
    assert (tmp_path / "t" / "dir" / "file.txt").read_bytes() == b"tar"


def test_extract_zip_rejects_traversal(tmp_path: Path) -> None:
    zpath = tmp_path / "evil.zip"
    with zipfile.ZipFile(zpath, "w") as zf:
        zf.writestr("../escaped.txt", "x")
    with pytest.raises(ValueError):
        extract_archive(zpath, tmp_path / "out")
    assert not (tmp_path / "escaped.txt").exists()


def test_extract_tar_rejects_traversal_and_symlink_escape(tmp_path: Path) -> None:
    tpath = tmp_path / "evil.tar"
    with tarfile.open(tpath, "w") as tf:
        info = tarfile.TarInfo("../escaped.txt")
        info.size = 1
        tf.addfile(info, io.BytesIO(b"x"))
    with pytest.raises(ValueError):
        extract_archive(tpath, tmp_path / "out")

    link_tar = tmp_path / "link.tar"
    with tarfile.open(link_tar, "w") as tf:
        link = tarfile.TarInfo("evil-link")
        link.type = tarfile.SYMTYPE
        link.linkname = "/etc/passwd"
        tf.addfile(link)
    with pytest.raises(tarfile.TarError):
        extract_archive(link_tar, tmp_path / "out2")
    assert not (tmp_path / "out2" / "evil-link").exists()
