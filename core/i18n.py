# SPDX-License-Identifier: GPL-3.0-or-later
from __future__ import annotations
from suite_common.i18n_base import set_language as _set, language as _lang, t as _t

_STRINGS: dict[str, dict[str, str]] = {
    "page_main": {"fr": "Accueil", "en": "Home"},
    "page_extract": {"fr": "Extraire", "en": "Extract"},
    "page_sync": {"fr": "Synchroniser", "en": "Sync"},
    "page_hub": {"fr": "Hub", "en": "Hub"},
    "page_saves": {"fr": "Sauvegardes", "en": "Saves"},
    "page_mods": {"fr": "Mods", "en": "Mods"},

}


def set_language(lang: str) -> None:
    _set(lang)


def language() -> str:
    return _lang()


def t(key: str, **kwargs: object) -> str:
    code = _lang()
    entry = _STRINGS.get(key, {})
    if key in entry:
        text = entry.get(code) or entry.get("fr") or key
        return text.format(**kwargs) if kwargs else text
    return _t(key, **kwargs)
