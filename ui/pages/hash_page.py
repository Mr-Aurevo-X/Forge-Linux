# SPDX-License-Identifier: GPL-3.0-or-later
from __future__ import annotations

import threading
from pathlib import Path

from gi.repository import Adw, GLib, Gtk

from core import i18n
from core.hasher import digest_matches, sha256_file
from suite_common.compat import open_file


class HashPage(Gtk.Box):
    def __init__(self, window: Adw.ApplicationWindow) -> None:
        super().__init__(orientation=Gtk.Orientation.VERTICAL, spacing=16)
        self._window = window
        self._file_path: Path | None = None
        self.set_margin_top(16)
        self.set_margin_bottom(16)
        self.set_margin_start(16)
        self.set_margin_end(16)

        intro = Gtk.Label(label=i18n.t("hash_intro"))
        intro.set_wrap(True)
        intro.set_xalign(0)
        self.append(intro)

        self._file_row = Adw.ActionRow(title=i18n.t("file"), subtitle=i18n.t("not_selected"))
        browse = Gtk.Button(label=i18n.t("browse"))
        browse.connect("clicked", self._pick_file)
        self._file_row.add_suffix(browse)
        self._file_row.set_activatable(False)
        self.append(self._file_row)

        self._expected = Gtk.Entry()
        self._expected.set_placeholder_text(i18n.t("expected_placeholder"))
        self.append(self._expected)

        actions = Gtk.Box(spacing=12)
        hash_btn = Gtk.Button(label=i18n.t("compute"))
        hash_btn.add_css_class("suggested-action")
        hash_btn.connect("clicked", self._compute)
        actions.append(hash_btn)
        verify_btn = Gtk.Button(label=i18n.t("verify"))
        verify_btn.connect("clicked", self._verify)
        actions.append(verify_btn)
        self.append(actions)

        self._result = Gtk.Label(label="")
        self._result.set_wrap(True)
        self._result.set_xalign(0)
        self._result.set_selectable(True)
        self.append(self._result)

        self._spinner = Gtk.Spinner()
        self.append(self._spinner)

    def _pick_file(self, _btn: Gtk.Button) -> None:
        open_file(self._window, self._on_file)

    def _on_file(self, path: Path) -> None:
        self._file_path = path
        self._file_row.set_subtitle(str(path))

    def _compute(self, _btn: Gtk.Button) -> None:
        if not self._file_path or not self._file_path.is_file():
            self._result.set_text(i18n.t("pick_file"))
            return
        self._run_hash(self._file_path, mode="compute")

    def _verify(self, _btn: Gtk.Button) -> None:
        if not self._file_path or not self._file_path.is_file():
            self._result.set_text(i18n.t("pick_file"))
            return
        expected = self._expected.get_text().strip()
        if not expected:
            self._result.set_text(i18n.t("need_expected"))
            return
        self._run_hash(self._file_path, mode="verify", expected=expected)

    def _run_hash(self, path: Path, mode: str, expected: str = "") -> None:
        self._spinner.start()

        def work() -> str:
            try:
                digest = sha256_file(path)
                if mode == "verify":
                    ok = digest_matches(digest, expected)
                    return i18n.t("match" if ok else "mismatch", digest=digest)
                return i18n.t("digest", digest=digest)
            except (OSError, ValueError) as exc:
                return f"Error: {exc}"

        def done(message: str) -> None:
            self._spinner.stop()
            self._result.set_text(message)

        def thread_main() -> None:
            message = work()
            GLib.idle_add(done, message)

        threading.Thread(target=thread_main, daemon=True).start()
