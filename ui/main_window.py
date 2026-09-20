# SPDX-License-Identifier: GPL-3.0-or-later
from __future__ import annotations

from gi.repository import Adw, Gtk

from suite_common.window_base import BaseMainWindow
from ui.pages.extract_page import ExtractPage
from ui.pages.hash_page import HashPage
from ui.pages.split_page import SplitPage


class MainWindow(BaseMainWindow):
    def __init__(self, application: Adw.Application) -> None:
        self._extract_page: ExtractPage | None = None
        super().__init__(
            application,
            default_page="extract",
            nav_items=[
                ("extract", "page_extract"),
                ("split", "page_split"),
                ("hash", "page_hash"),
            ],
            page_factory=self._factory,
        )

    def _factory(self, key: str) -> Gtk.Widget:
        if key == "extract":
            self._extract_page = ExtractPage(self)
            return self._extract_page
        if key == "split":
            return SplitPage(self)
        if key == "hash":
            return HashPage(self)
        raise KeyError(key)
