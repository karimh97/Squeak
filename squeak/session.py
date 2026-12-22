"""One tracked session per folder, with the master CSV as the saved roster."""

import re
from datetime import datetime
from pathlib import Path
from shutil import copyfile
from tempfile import mkdtemp, TemporaryDirectory

from .exporter import append_to_master, export_trial
from .scorer import Scorer


def _label(value: str) -> str:
    return re.sub(r"[^\w-]+", "-", value).strip("-_")[:48] or "session"


class Session:
    def __init__(self, parent: Path, name: str, target: int):
        self.name = name.strip()
        if not self.name or target < 1:
            raise ValueError("Enter a session name and the expected number of animals.")
        self.target = target
        self.animals: list[str] = []
        self.trials: list[Path] = []
        parent.mkdir(parents=True, exist_ok=True)
        prefix = f"Squeak_{_label(self.name)}_{datetime.now():%Y%m%d_%H%M%S}_"
        self.folder = Path(mkdtemp(prefix=prefix, dir=parent))
        self.master = self.folder / "master.csv"

    def validate(self, animal: str) -> None:
        if not animal.strip():
            raise ValueError("Enter an animal ID before starting the trial.")
        if animal.strip().casefold() in (a.casefold() for a in self.animals):
            raise ValueError("This animal ID is already saved in this session.")
        if len(self.animals) >= self.target:
            raise ValueError("All animals are saved. Finish this session first.")

    def save(self, scorer: Scorer, meta: dict) -> None:
        animal = meta["animal_id"].strip()
        self.validate(animal)
        number = len(self.animals) + 1
        filename = f"{number:03d}_{_label(animal)}.csv"
        record = dict(meta, session=self.name, animal_id=animal, animal_number=number,
                      expected_animals=self.target, trial_file=filename)
        # Stage both writes beside the originals. A locked master can be retried
        # without truncating earlier rows or counting this animal twice.
        with TemporaryDirectory(dir=self.folder) as temp:
            trial = Path(temp) / filename
            master = Path(temp) / self.master.name
            export_trial(trial, record, scorer)
            if self.animals:
                copyfile(self.master, master)
            append_to_master(master, record, scorer)
            trial.replace(self.folder / filename)
            master.replace(self.master)
        self.animals.append(animal)
        self.trials.append(self.folder / filename)

    def copy_csvs(self, destination: Path) -> None:
        destination.mkdir()
        try:
            for source in [*self.trials, self.master]:
                copyfile(source, destination / source.name)
        except OSError:
            # Only remove files from the new copy, never the session originals.
            for source in [*self.trials, self.master]:
                (destination / source.name).unlink(missing_ok=True)
            destination.rmdir()
            raise
