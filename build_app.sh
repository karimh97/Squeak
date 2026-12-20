#!/bin/bash
# Build Sniff as a standalone double-clickable app.
# macOS  -> dist/Sniff.app
# Linux  -> dist/Sniff/Sniff
# Windows-> dist/Sniff/Sniff.exe
#
# After first build, double-click dist/Sniff.app (or drag it into /Applications).

set -euo pipefail
cd "$(dirname "$0")"

if [ ! -d ".venv" ]; then
    echo "==> Creating virtual environment"
    python3 -m venv .venv
    .venv/bin/python -m pip install --upgrade pip
    .venv/bin/python -m pip install -r requirements.txt
fi

echo "==> Installing PyInstaller (if needed)"
.venv/bin/python -m pip install --quiet pyinstaller

echo "==> Cleaning previous build"
rm -rf build dist

echo "==> Running PyInstaller"
PYINSTALLER_CONFIG_DIR="$PWD/.pyinstaller" \
    .venv/bin/python -m PyInstaller sniff.spec --noconfirm --clean

if [[ "$OSTYPE" == "darwin"* ]] && [ -d "dist/Sniff.app" ]; then
    echo "==> Cleaning bundle metadata and applying an ad-hoc signature"
    if xattr -cr dist/Sniff.app 2>/dev/null \
        && codesign --force --deep --sign - dist/Sniff.app; then
        echo "==> Ad-hoc signature applied"
    else
        echo "==> Warning: the app was built, but macOS could not apply an ad-hoc signature." >&2
        echo "    This can happen in cloud-synced folders. Move the project to a local folder and rebuild." >&2
    fi
fi

echo ""
echo "✓ Build complete."
if [ -d "dist/Sniff.app" ]; then
    echo "  → dist/Sniff.app  (drag into /Applications, or double-click to launch)"
elif [ -f "dist/Sniff/Sniff.exe" ]; then
    echo "  → dist/Sniff/Sniff.exe"
else
    echo "  → dist/Sniff/Sniff"
fi
