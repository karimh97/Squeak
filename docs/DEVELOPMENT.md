# Develop Squeak

From the repository root, run `./run.sh` on macOS or Linux. This creates a virtual environment and installs the dependencies. Alternatively, install `requirements.txt` in a Python 3.11 environment and run `python app.py`.

Run `python -m unittest discover -s tests -v`. Set `QT_QPA_PLATFORM=offscreen` for headless tests.

Build locally with `./build_app.sh` on Mac or install PyInstaller and run `pyinstaller squeak.spec --noconfirm --clean`. The Python package remains `squeak` for compatibility.

[Publish a release](RELEASING.md)
