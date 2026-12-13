# SPDX-License-Identifier: GPL-3.0-or-later
from __future__ import annotations

import threading
from pathlib import Path

from gi.repository import Adw, GLib, Gtk

from core import i18n
from suite_common.compat import open_file, select_folder
from suite_common.file_split import split_file


class SplitPage(Gtk.Box):
    def __init__(self, window: Adw.ApplicationWindow) -> None:
        super().__init__(orientation=Gtk.Orientation.VERTICAL, spacing=16)
        self._window = window
        self._source: Path | None = None
        self._dest: Path | None = None
        self.set_margin_top(16)
        self.set_margin_bottom(16)
        self.set_margin_start(16)
        self.set_margin_end(16)

        intro = Gtk.Label(label=i18n.t("split_intro"))
        intro.set_wrap(True)
        intro.set_xalign(0)
        self.append(intro)

        self._file_row = Adw.ActionRow(title=i18n.t("file"), subtitle=i18n.t("not_selected"))
        file_btn = Gtk.Button(label=i18n.t("browse"))
        file_btn.connect("clicked", lambda *_: open_file(self._window, self._on_file))
        self._file_row.add_suffix(file_btn)
        self._file_row.set_activatable(False)
        self.append(self._file_row)

        self._dest_row = Adw.ActionRow(title=i18n.t("destination"), subtitle=i18n.t("not_selected"))
        dest_btn = Gtk.Button(label=i18n.t("browse"))
        dest_btn.connect("clicked", lambda *_: select_folder(self._window, self._on_dest))
        self._dest_row.add_suffix(dest_btn)
        self._dest_row.set_activatable(False)
        self.append(self._dest_row)

        split_btn = Gtk.Button(label=i18n.t("split"))
        split_btn.add_css_class("suggested-action")
        split_btn.connect("clicked", self._split)
        self.append(split_btn)

        self._status = Gtk.Label(label="")
        self._status.set_wrap(True)
        self._status.set_xalign(0)
        self.append(self._status)

    def _on_file(self, path: Path) -> None:
        self._source = path
        self._file_row.set_subtitle(str(path))

    def _on_dest(self, path: Path) -> None:
        self._dest = path
        self._dest_row.set_subtitle(str(path))

    def _split(self, _btn: Gtk.Button) -> None:
        if not self._source or not self._source.is_file() or not self._dest:
            self._status.set_text(i18n.t("pick_both"))
            return

        source, dest = self._source, self._dest

        def work() -> str:
            try:
                parts = split_file(source, dest)
            except OSError as exc:
                return f"Error: {exc}"
            return i18n.t("split_done", count=len(parts), path=str(dest))

        def done(message: str) -> None:
            self._status.set_text(message)

        def thread_main() -> None:
            msg = work()
            GLib.idle_add(done, msg)

        threading.Thread(target=thread_main, daemon=True).start()
