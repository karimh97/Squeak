"""Run python -m squeak.icon on macOS to package the approved 1024px PNG."""

import struct
import subprocess
from pathlib import Path
from tempfile import TemporaryDirectory


def main():
    assets = Path(__file__).resolve().parent.parent / "build_assets"
    source = assets / "icon.png"
    with TemporaryDirectory() as temp:
        folder = Path(temp) / "Squeak.iconset"
        folder.mkdir()
        images = {}
        for size in (16, 20, 24, 32, 40, 48, 64, 128, 256, 512, 1024):
            path = Path(temp) / f"{size}.png"
            subprocess.run(["sips", "-Z", str(size), str(source), "--out", str(path)],
                           check=True, stdout=subprocess.DEVNULL)
            images[size] = path.read_bytes()
        for size in (16, 32, 128, 256, 512):
            (folder / f"icon_{size}x{size}.png").write_bytes(images[size])
            (folder / f"icon_{size}x{size}@2x.png").write_bytes(images[size * 2])
        subprocess.run(["iconutil", "-c", "icns", str(folder), "-o",
                        str(assets / "icon.icns")], check=True)

    (assets / "icon_256.png").write_bytes(images[256])
    # ICO directory entries point to complete PNGs. Zero denotes 256 pixels.
    sizes = [size for size in images if size <= 256]
    header = struct.pack("<HHH", 0, 1, len(sizes))
    offset = len(header) + 16 * len(sizes)
    for size in sizes:
        length = len(images[size])
        header += struct.pack("<BBBBHHII", size % 256, size % 256, 0, 0, 1, 32, length, offset)
        offset += length
    (assets / "icon.ico").write_bytes(header + b"".join(images[s] for s in sizes))


if __name__ == "__main__":
    main()
