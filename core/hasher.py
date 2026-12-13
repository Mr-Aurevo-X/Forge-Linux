# SPDX-License-Identifier: GPL-3.0-or-later
from __future__ import annotations

import hashlib
import hmac
import re
from pathlib import Path

_HEX64 = re.compile(r"[0-9a-f]{64}")


def sha256_file(path: Path, chunk_size: int = 1024 * 1024) -> str:
    digest = hashlib.sha256()
    with path.open("rb") as handle:
        while chunk := handle.read(chunk_size):
            digest.update(chunk)
    return digest.hexdigest()


def normalize_expected(expected: str) -> str:
    """Accept a bare digest, "sha256:<digest>" or a sha256sum line ("<digest>  file")."""
    text = expected.strip().lower().removeprefix("sha256:").strip()
    token = text.split()[0] if text else ""
    token = token.lstrip("\\")  # sha256sum escapes lines with special file names
    if not _HEX64.fullmatch(token):
        raise ValueError("Expected value is not a SHA-256 digest (64 hex characters)")
    return token


def digest_matches(digest: str, expected: str) -> bool:
    return hmac.compare_digest(digest.lower(), normalize_expected(expected))


def verify_file(path: Path, expected: str) -> bool:
    normalized = normalize_expected(expected)
    return hmac.compare_digest(sha256_file(path), normalized)
