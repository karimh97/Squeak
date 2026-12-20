# Publish Sniff

1. Update the version in `squeak/__init__.py`, CITATION.cff and the README citation. Merge the tested changes into main.
2. Run **Actions > Build release apps** manually for preview builds if needed.
3. Push a matching version tag such as `v1.1.0` on the merged commit. The workflow verifies the version, tests the app and builds Windows, Apple Silicon and Intel packages before publishing the release.
4. Check all three ZIP links and SHA256SUMS.txt from the [download section](../README.md#download-sniff). Test launch, scoring, recording and export on each target platform before study use.

The current builds lack publisher signing and macOS notarization.
