"""Application entry point."""

import sys
from pathlib import Path

from PySide6.QtGui import QIcon
from PySide6.QtWidgets import QApplication

from .main_window import MainWindow
from .theme import manager as theme_manager


def main() -> int:
    app = QApplication.instance() or QApplication(sys.argv)
    app.setApplicationName("Squeak")
    app.setApplicationDisplayName("Squeak")
    app.setOrganizationName("Squeak")
    app.setStyle("Fusion")

    # Apply whichever theme the user last picked (defaults to dark).
    theme_manager().apply()

    repo_root = Path(getattr(sys, "_MEIPASS", Path(__file__).resolve().parent.parent))
    icns = repo_root / "build_assets" / "icon.icns"
    png  = repo_root / "build_assets" / "icon.png"
    ico = repo_root / "build_assets" / "icon.ico"
    native = {"darwin": icns, "win32": ico}.get(sys.platform, png)
    icon = QIcon(str(native))
    app.setWindowIcon(QIcon(str(png)) if icon.isNull() else icon)

    win = MainWindow()
    win.show()
    return app.exec()


if __name__ == "__main__":
    sys.exit(main())
