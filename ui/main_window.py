# SPDX-License-Identifier: GPL-3.0-or-later
from __future__ import annotations

from gi.repository import Adw, Gtk

from core import i18n, updater
from suite_common.nav import SimpleNav
from suite_common.window_base import BaseMainWindow
from ui.pages.extract_page import ExtractPage


class MainWindow(BaseMainWindow):
    def __init__(self, application: Adw.Application) -> None:
        self._extract_page: ExtractPage | None = None
        nav = SimpleNav(
            [("extract", i18n.t("page_extract"))],
            on_selected=self.show_page,
            initial="extract",
        )
        super().__init__(
            application,
            default_page="extract",
            page_titles={"extract": i18n.t("page_extract")},
            page_factory=self._factory,
            nav_widget=nav,
        )

    def _factory(self, key: str) -> Gtk.Widget:
        if key == "extract":
            self._extract_page = ExtractPage(self)
            return self._extract_page
        raise KeyError(key)
