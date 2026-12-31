"""Top-level window: stacked setup / scoring / results."""

from __future__ import annotations

from pathlib import Path

from PySide6.QtCore import QSettings, QTimer, QUrl, Qt
from PySide6.QtGui import QAction, QDesktopServices, QKeySequence, QShortcut
from PySide6.QtWidgets import (
    QFileDialog, QHBoxLayout, QInputDialog, QLabel, QMainWindow, QMessageBox,
    QProgressBar, QPushButton, QStackedWidget, QVBoxLayout, QWidget,
)

from . import __version__
from .results_view import ResultsView
from .scoring_view import ScoringView
from .session import Session
from .setup_view import SetupView, TrialConfig
from .update_checker import (
    LATEST_RELEASE_PAGE,
    ReleaseInfo,
    UpdateChecker,
    is_newer_version,
)


class MainWindow(QMainWindow):
    def __init__(
        self,
        update_checker: UpdateChecker | None = None,
        automatic_update_checks: bool = True,
    ) -> None:
        super().__init__()
        self.setWindowTitle(f"Squeak {__version__}")
        self.resize(1320, 860)
        self.setMinimumSize(1100, 720)

        self.stack = QStackedWidget()
        central = QWidget()
        self.setCentralWidget(central)
        layout = QVBoxLayout(central)
        layout.setContentsMargins(0, 0, 0, 0)
        layout.setSpacing(0)
        self.tracker = QWidget()
        bar = QHBoxLayout(self.tracker)
        bar.setContentsMargins(40, 12, 40, 0)
        bar.setSpacing(16)
        self.session_title = QLabel()
        self.session_title.setTextFormat(Qt.PlainText)
        self.session_title.setObjectName("H2")
        self.progress = QProgressBar()
        self.progress.setTextVisible(False)
        self.progress.setFixedHeight(8)
        self.progress.setAccessibleName("Animals saved")
        self.count = QLabel()
        self.count.setObjectName("StatusText")
        self.finish = QPushButton("Finish session")
        self.finish.clicked.connect(self._finish_session)
        bar.addWidget(self.session_title)
        bar.addWidget(self.progress, 1)
        bar.addWidget(self.count)
        bar.addWidget(self.finish)
        layout.addWidget(self.tracker)
        layout.addWidget(self.stack, 1)
        self.tracker.hide()
        self.session: Session | None = None
        self.unsaved = False

        self.setup_view = SetupView()
        self.scoring_view = ScoringView()
        self.results_view = ResultsView()

        for w in (self.setup_view, self.scoring_view, self.results_view):
            self.stack.addWidget(w)

        self.setup_view.start_requested.connect(self._on_start_trial)
        self.setup_view.track_btn.clicked.connect(self._start_session)
        self.results_view.next_animal.clicked.connect(self._next_animal)
        self.results_view.retry_save.clicked.connect(self._save_animal)
        self.stack.currentChanged.connect(self._refresh_tracker)
        self.scoring_view.trial_finished.connect(self._on_trial_finished)
        self.scoring_view.exit_requested.connect(self._show_setup)
        self.results_view.new_trial_requested.connect(self._on_new_trial_same_config)
        self.results_view.back_to_setup_requested.connect(self._show_setup)

        self._last_config: TrialConfig | None = None
        self._pending_update: ReleaseInfo | None = None
        self._manual_update_check = False
        self._settings = QSettings("Squeak", "Squeak")

        self.update_checker = update_checker or UpdateChecker(self)
        self.update_checker.completed.connect(self._on_update_check_completed)
        self.update_checker.failed.connect(self._on_update_check_failed)
        self._build_help_menu()
        self.stack.currentChanged.connect(self._refresh_update_action)

        quit_sc = QShortcut(QKeySequence.Quit, self)
        quit_sc.activated.connect(self.close)

        if automatic_update_checks:
            QTimer.singleShot(1_500, self._check_for_updates)

    def _build_help_menu(self) -> None:
        help_menu = self.menuBar().addMenu("&Help")
        self.check_updates_action = QAction("Check for Updates...", self)
        self.check_updates_action.triggered.connect(
            lambda _checked=False: self._check_for_updates(manual=True)
        )
        help_menu.addAction(self.check_updates_action)
        help_menu.addSeparator()

        about_action = QAction("About Squeak", self)
        about_action.triggered.connect(self._show_about)
        help_menu.addAction(about_action)

    # ------------------------------------------------------------------
    def _show_setup(self) -> None:
        self.stack.setCurrentWidget(self.setup_view)
        if self._pending_update is not None:
            release = self._pending_update
            self._pending_update = None
            QTimer.singleShot(0, lambda: self._offer_update(release))

    def _refresh_update_action(self) -> None:
        self.check_updates_action.setEnabled(
            self.stack.currentWidget() is self.setup_view and not self._manual_update_check
        )

    def _on_start_trial(self, config: TrialConfig) -> None:
        if self.session:
            try:
                self.session.validate(config.animal_id)
            except ValueError as exc:
                QMessageBox.warning(self, "Animal ID", str(exc))
                return
            config.data_dir = self.session.folder
        self._last_config = config
        self.scoring_view.load_trial(config)
        self.stack.setCurrentWidget(self.scoring_view)

    def _on_trial_finished(self, scorer, meta: dict) -> None:
        self.results_view.load_results(scorer, meta)
        self.stack.setCurrentWidget(self.results_view)
        if self.session:
            self._save_animal()
        elif scorer.threshold and scorer.is_complete():
            self.results_view.autosave_trial()

    def _start_session(self) -> None:
        setup = self.setup_view
        name = setup.session.text().strip()
        if not name:
            name, ok = QInputDialog.getText(self, "Track session", "Session name")
            if not ok:
                return
        target, ok = QInputDialog.getInt(
            self, "Track session", "Expected number of animals", 12, 1, 9999
        )
        if not ok:
            return
        try:
            self.session = Session(Path(setup.data_dir_edit.text()).expanduser(), name, target)
        except (OSError, ValueError) as exc:
            QMessageBox.warning(self, "Cannot start session", str(exc))
            return
        setup.session.setText(self.session.name)
        self._set_tracking(True)
        self._refresh_tracker()
        setup.animal_id.setFocus()
        setup.animal_id.selectAll()

    def _set_tracking(self, active: bool) -> None:
        setup = self.setup_view
        setup.track_btn.setVisible(not active)
        setup.session.setReadOnly(active)
        setup.data_browse_btn.setEnabled(not active)
        self.results_view.set_tracking(active)
        self.tracker.setVisible(active)

    def _refresh_tracker(self) -> None:
        session = self.session
        if not session:
            return
        saved = len(session.animals)
        self.session_title.setText(self.session_title.fontMetrics().elidedText(
            session.name, Qt.ElideRight, 260
        ))
        self.session_title.setToolTip(str(session.folder))
        self.progress.setRange(0, session.target)
        self.progress.setValue(saved)
        self.count.setText(f"{saved} of {session.target} animals saved")
        self.count.setToolTip(", ".join(session.animals))
        self.finish.setEnabled(not self.unsaved and self.stack.currentWidget() is not self.scoring_view)
        self.finish.setText("Save and finish session" if saved else "Cancel session")
        self.results_view.next_animal.setVisible(not self.unsaved and saved < session.target)
        self.results_view.retry_save.setVisible(self.unsaved)

    def _save_animal(self) -> None:
        view = self.results_view
        try:
            self.session.save(view.scorer, view.meta)
        except (OSError, ValueError) as exc:
            self.unsaved = True
            view.session_note.setText("Trial not saved. Resolve the file error and retry.")
            self._refresh_tracker()
            QMessageBox.critical(self, "Could not save trial", str(exc))
            return
        self.unsaved = False
        self._refresh_tracker()
        view.session_note.setText(f"Saved {self.session.animals[-1]} and updated master.csv")
        view.session_note.setToolTip(str(self.session.folder))

    def _next_animal(self) -> None:
        self.setup_view.animal_id.clear()
        self._show_setup()
        self.setup_view.animal_id.setFocus()

    def _finish_session(self) -> None:
        session = self.session
        saved = len(session.animals)
        if saved:
            dialog = QMessageBox(self)
            dialog.setTextFormat(Qt.PlainText)
            dialog.setWindowTitle("Finish session")
            title = "Finish early?" if saved < session.target else "Session complete"
            dialog.setText(f"{title}  {saved} of {session.target} animals saved")
            dialog.setInformativeText(
                f"master.csv and {saved} individual CSV files are saved in\n{session.folder}"
            )
            dialog.setDetailedText("\n".join(session.animals))
            done = dialog.addButton("Finish", QMessageBox.AcceptRole)
            copy = dialog.addButton("Save CSV copy...", QMessageBox.ActionRole)
            cancel = dialog.addButton(QMessageBox.Cancel)
            dialog.setDefaultButton(cancel if saved < session.target else done)
            dialog.exec()
            if dialog.clickedButton() is copy:
                parent = QFileDialog.getExistingDirectory(self, "Save session copy")
                if not parent:
                    return
                dest = Path(parent) / session.folder.name
                if session.folder.resolve() in dest.resolve().parents:
                    QMessageBox.warning(self, "Choose another folder", "Choose a location outside this session.")
                    return
                try:
                    session.copy_csvs(dest)
                except OSError as exc:
                    QMessageBox.warning(self, "Copy failed", str(exc))
                    return
            elif dialog.clickedButton() is not done:
                return
        else:
            try:
                session.folder.rmdir()
            except OSError:
                pass  # Preserve recordings from discarded trials.
        self.session = None
        self._set_tracking(False)
        self._next_animal()

    def closeEvent(self, event) -> None:
        if self.session:
            if self.stack.currentWidget() is self.scoring_view:
                event.ignore()
                QMessageBox.information(self, "Trial open", "Use Stop to save the trial or Back to discard it before closing.")
                return
            message = ("The current trial is unsaved." if self.unsaved else
                       "Saved files will remain, but the tracker cannot resume after closing.")
            if QMessageBox.question(self, "Close session?", message + " Close anyway?",
                                    QMessageBox.Yes | QMessageBox.No, QMessageBox.No) != QMessageBox.Yes:
                event.ignore()
                return
        super().closeEvent(event)

    def _on_new_trial_same_config(self) -> None:
        if self._last_config is None:
            self._show_setup(); return
        self.scoring_view.load_trial(self._last_config)
        self.stack.setCurrentWidget(self.scoring_view)

    # ------------------------------------------------------------------
    def _check_for_updates(self, manual: bool = False) -> None:
        if not self.update_checker.check():
            if manual:
                QMessageBox.information(
                    self, "Checking for updates", "An update check is already running."
                )
            return
        self._manual_update_check = manual
        self.check_updates_action.setEnabled(False)

    def _on_update_check_completed(self, release: ReleaseInfo) -> None:
        manual = self._manual_update_check
        self._manual_update_check = False
        self._refresh_update_action()
        manual = manual and self.stack.currentWidget() is self.setup_view

        try:
            newer = is_newer_version(release.version)
        except ValueError:
            if manual:
                QMessageBox.warning(
                    self, "Update check failed", "GitHub returned an invalid version."
                )
            return

        if not newer:
            if manual:
                QMessageBox.information(
                    self,
                    "Squeak is up to date",
                    f"You are using the latest version of Squeak ({__version__}).",
                )
            return

        skipped = str(self._settings.value("updates/skipped_version", ""))
        if not manual and skipped == release.version:
            return

        self._offer_update(release)

    def _offer_update(self, release: ReleaseInfo) -> None:
        if self.stack.currentWidget() is not self.setup_view:
            self._pending_update = release
            return
        self._show_update_prompt(release)

    def _on_update_check_failed(self, message: str) -> None:
        manual = self._manual_update_check
        self._manual_update_check = False
        self._refresh_update_action()
        if manual and self.stack.currentWidget() is self.setup_view:
            QMessageBox.warning(self, "Update check failed", message)

    def _show_update_prompt(self, release: ReleaseInfo) -> None:
        dialog = QMessageBox(self)
        dialog.setIcon(QMessageBox.Icon.Information)
        dialog.setWindowTitle("Squeak update available")
        dialog.setText(f"Squeak {release.version} is available")
        dialog.setInformativeText(
            f"You are using Squeak {__version__}. Updating is optional, so you "
            "can keep the same version for an active experiment."
        )
        if release.notes:
            dialog.setDetailedText(release.notes[:8_000])

        view_button = dialog.addButton(
            "View release", QMessageBox.ButtonRole.AcceptRole
        )
        dialog.addButton("Remind me later", QMessageBox.ButtonRole.RejectRole)
        skip_button = dialog.addButton(
            "Skip this version", QMessageBox.ButtonRole.DestructiveRole
        )
        dialog.setDefaultButton(view_button)
        dialog.exec()

        if dialog.clickedButton() is view_button:
            QDesktopServices.openUrl(QUrl(LATEST_RELEASE_PAGE))
        elif dialog.clickedButton() is skip_button:
            self._settings.setValue("updates/skipped_version", release.version)

    def _show_about(self) -> None:
        QMessageBox.about(
            self,
            "About Squeak",
            f"Squeak {__version__}\n\n"
            "Manual scoring for rodent object exploration.\n"
            "Created by Karim Abouelnaga.",
        )
