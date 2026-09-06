# SPDX-License-Identifier: GPL-3.0-or-later
from __future__ import annotations

import threading
from pathlib import Path

from gi.repository import Adw, GLib, Gtk

from core import i18n
from core.extractor import extract_archive, is_supported_archive
from suite_common.compat import open_file, select_folder


class ExtractPage(Gtk.Box):
    def __init__(self, window: Adw.ApplicationWindow) -> None:
        super().__init__(orientation=Gtk.Orientation.VERTICAL, spacing=16)
        self._window = window
        self._archive_path: Path | None = None
        self._destination_path: Path | None = None
        self.set_margin_top(16)
        self.set_margin_bottom(16)
        self.set_margin_start(16)
        self.set_margin_end(16)

        intro = Gtk.Label(
            label="Extract zip and tar archives. 7z support planned in a later release."
        )
        intro.set_wrap(True)
        intro.set_xalign(0)
        self.append(intro)

        self._archive_row = self._path_row("Archive", self._pick_archive)
        self._destination_row = self._path_row("Destination", self._pick_destination)
        self.append(self._archive_row)
        self.append(self._destination_row)

        actions = Gtk.Box(spacing=12)
        extract_btn = Gtk.Button(label="Extract")
        extract_btn.add_css_class("suggested-action")
        extract_btn.connect("clicked", self._on_extract)
        actions.append(extract_btn)
        self.append(actions)

        self._status = Gtk.Label(label="Choose an archive and a destination.")
        self._status.set_wrap(True)
        self._status.set_xalign(0)
        self._status.add_css_class("dim-label")
        self.append(self._status)

        self._spinner = Gtk.Spinner()
        self._spinner.set_visible(False)
        self.append(self._spinner)

    def _path_row(self, title: str, callback) -> Adw.ActionRow:
        row = Adw.ActionRow(title=title, subtitle="Not selected")
        button = Gtk.Button(label="Browse")
        button.connect("clicked", callback)
        row.add_suffix(button)
        row.set_activatable(False)
        return row

    def _pick_archive(self, _button: Gtk.Button) -> None:
        open_file(self._window, self._on_archive_path)

    def _pick_destination(self, _button: Gtk.Button) -> None:
        select_folder(self._window, self._on_destination_path)

    def _on_archive_path(self, path: Path) -> None:
        if not path.is_file() or not is_supported_archive(path):
            self._set_status("Unsupported or missing archive file.")
            return
        self._archive_path = path
        self._archive_row.set_subtitle(str(path))

    def _on_destination_path(self, path: Path) -> None:
        self._destination_path = path
        self._destination_row.set_subtitle(str(path))

    def _on_extract(self, _button: Gtk.Button) -> None:
        if not self._archive_path or not self._destination_path:
            self._set_status("Select both archive and destination first.")
            return
        self._spinner.set_visible(True)
        self._spinner.start()
        archive = self._archive_path
        destination = self._destination_path

        def work() -> bool:
            try:
                extract_archive(archive, destination)
                return True
            except Exception as exc:  # noqa: BLE001
                GLib.idle_add(self._set_status, f"Error: {exc}")
                return False

        def done(success: bool) -> None:
            self._spinner.stop()
            self._spinner.set_visible(False)
            if success:
                self._set_status(f"Extracted to {destination}")

        def thread_main() -> None:
            ok = work()
            GLib.idle_add(done, ok)

        threading.Thread(target=thread_main, daemon=True).start()

    def _set_status(self, message: str) -> None:
        self._status.set_text(message)
