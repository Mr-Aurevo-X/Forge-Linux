# SPDX-License-Identifier: GPL-3.0-or-later
from __future__ import annotations
from suite_common.i18n_base import set_language as _set, language as _lang, t as _t

_STRINGS: dict[str, dict[str, str]] = {
    "page_main": {"fr": "Accueil", "en": "Home"},
    "page_extract": {"fr": "Extraire", "en": "Extract"},
    "page_split": {"fr": "Découper", "en": "Split"},
    "split_intro": {
        "fr": "Découpe un gros fichier en morceaux de 1 GiB (Shardrift).",
        "en": "Split a large file into 1 GiB chunks (Shardrift).",
    },
    "file": {"fr": "Fichier", "en": "File"},
    "destination": {"fr": "Destination", "en": "Destination"},
    "not_selected": {"fr": "Non sélectionné", "en": "Not selected"},
    "browse": {"fr": "Parcourir", "en": "Browse"},
    "extract_intro": {
        "fr": "Extrait les archives zip et tar (gz, xz). Le 7z est prévu pour une version ultérieure.",
        "en": "Extract zip and tar archives (gz, xz). 7z support planned in a later release.",
    },
    "archive": {"fr": "Archive", "en": "Archive"},
    "extract": {"fr": "Extraire", "en": "Extract"},
    "extract_hint": {"fr": "Choisissez une archive et une destination.", "en": "Choose an archive and a destination."},
    "unsupported_archive": {"fr": "Archive absente ou non prise en charge.", "en": "Unsupported or missing archive file."},
    "extract_need_both": {"fr": "Sélectionnez l'archive et la destination.", "en": "Select both archive and destination first."},
    "extract_error": {"fr": "Erreur : {message}", "en": "Error: {message}"},
    "extracted_to": {"fr": "Extrait vers {path}", "en": "Extracted to {path}"},
    "split": {"fr": "Découper", "en": "Split"},
    "pick_both": {"fr": "Sélectionnez fichier et destination.", "en": "Select file and destination."},
    "split_done": {"fr": "{count} parties créées dans {path}", "en": "{count} parts created in {path}"},
    "page_hash": {"fr": "Intégrité", "en": "Integrity"},
    "hash_intro": {
        "fr": "Calcule et vérifie des empreintes SHA-256 (Hashbrand).",
        "en": "Compute and verify SHA-256 checksums (Hashbrand).",
    },
    "compute": {"fr": "Calculer", "en": "Compute"},
    "verify": {"fr": "Vérifier", "en": "Verify"},
    "pick_file": {"fr": "Sélectionnez un fichier.", "en": "Select a file first."},
    "need_expected": {"fr": "Entrez le hash attendu.", "en": "Enter the expected hash."},
    "expected_placeholder": {"fr": "sha256 attendu (optionnel)", "en": "expected sha256 (optional)"},
    "digest": {"fr": "SHA-256 : {digest}", "en": "SHA-256: {digest}"},
    "match": {"fr": "✓ Correspond — {digest}", "en": "✓ Match — {digest}"},
    "mismatch": {"fr": "✗ Ne correspond pas — {digest}", "en": "✗ Mismatch — {digest}"},
}


def set_language(lang: str) -> None:
    _set(lang)


def language() -> str:
    return _lang()


def t(key: str, **kwargs: object) -> str:
    code = _lang()
    entry = _STRINGS.get(key, {})
    if entry:
        text = entry.get(code) or entry.get("fr") or key
        return text.format(**kwargs) if kwargs else text
    return _t(key, **kwargs)
