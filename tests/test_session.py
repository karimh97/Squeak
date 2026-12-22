import csv
from pathlib import Path
from tempfile import TemporaryDirectory
from unittest import TestCase
from unittest.mock import patch

from PySide6.QtCore import QTimer
from PySide6.QtWidgets import QApplication, QFileDialog, QInputDialog, QMessageBox

from squeak.main_window import MainWindow


class SessionTests(TestCase):
    def setUp(self):
        self.app = QApplication.instance() or QApplication([])
        temp = TemporaryDirectory()
        self.addCleanup(temp.cleanup)
        self.root = Path(temp.name)
        for key, value in (("CONFIG_DIR", self.root), ("LAST_CONFIG_PATH", self.root / "last.json")):
            mock = patch("squeak.setup_view." + key, value)
            mock.start()
            self.addCleanup(mock.stop)
        self.w = MainWindow(automatic_update_checks=False)
        self.addCleanup(self.w.deleteLater)
        self.setup = self.w.setup_view
        self.setup.radio_none.setChecked(True)
        self.setup.session.setText("Choice")
        self.setup.data_dir_edit.setText(str(self.root))
        with patch.object(QInputDialog, "getInt", return_value=(12, True)):
            self.setup.track_btn.click()
        self.session = self.w.session

    def trial(self, animal):
        self.setup.animal_id.setText(animal)
        self.setup._on_start()
        self.assertFalse(self.w.finish.isEnabled())
        scoring = self.w.scoring_view
        scoring._on_start_clicked()
        scoring._on_toggle_object("Object A")
        scoring._finish_trial(manual=True)

    def rows(self):
        with self.session.master.open(newline="") as stream:
            return list(csv.DictReader(stream))

    def test_full_session(self):
        for n in range(1, 13):
            self.trial(f"R{n}")
            self.assertEqual(self.w.progress.value(), n)
            self.assertEqual(len(self.rows()), n)
            if n < 12:
                self.w.results_view.next_animal.click()
                self.assertEqual(self.setup.animal_id.text(), "")
        self.assertTrue(self.w.results_view.next_animal.isHidden())
        for n, row in enumerate(self.rows(), 1):
            self.assertEqual(row["animal_id"], f"R{n}")
            self.assertEqual(row["end_reason"], "manual")
            trial = self.session.folder / row["trial_file"]
            self.assertIn("Event log", trial.read_text())
        destination = self.root / "archive"
        destination.mkdir()

        def choose_copy():
            dialog = self.app.activeModalWidget()
            for button in dialog.buttons():
                if button.text().startswith("Save"):
                    button.click()
                    return
            dialog.reject()

        with patch.object(QFileDialog, "getExistingDirectory", return_value=str(destination)):
            QTimer.singleShot(0, choose_copy)
            self.w.finish.click()
        self.assertIsNone(self.w.session)
        archive = destination / self.session.folder.name
        self.assertEqual(len(list(archive.glob("*.csv"))), 13)
        for file in self.session.folder.glob("*.csv"):
            self.assertEqual(file.read_bytes(), (archive / file.name).read_bytes())

    def test_locked_master_and_duplicate(self):
        self.trial("R1")
        self.w.results_view.next_animal.click()
        for invalid in (" ", " r1 "):
            with self.assertRaises(ValueError):
                self.session.validate(invalid)
        with patch("squeak.session.copyfile", side_effect=PermissionError), patch.object(QMessageBox, "critical"):
            self.trial("R2")
        self.assertEqual(len(self.rows()), 1)
        self.assertFalse(self.w.finish.isEnabled())
        self.assertTrue(self.w.results_view.next_animal.isHidden())
        self.w.results_view.retry_save.click()
        self.assertEqual([r["animal_id"] for r in self.rows()], ["R1", "R2"])
