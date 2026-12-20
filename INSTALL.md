# Install Sniff

[Download for your computer](README.md#download-sniff) or open [Releases](https://github.com/karimh97/Sniff/releases/latest) and expand **Assets**. Choose the app ZIP for your computer. No account or Python installation is needed.

## Mac

1. Open **Apple menu > About This Mac**. Choose **Apple Silicon** for an Apple M-series chip or **Intel** for an Intel processor.
2. Double-click the downloaded ZIP. Drag **Sniff.app** to **Applications** and open it there.
3. This build has no Apple Developer ID signature or notarization. If Apple cannot verify it, dismiss the alert. Only if you trust the source and have verified the download, go to **System Settings > Privacy & Security > Security**, find Sniff, select **Open Anyway** and confirm. See [Apple's guidance](https://support.apple.com/en-us/102445).
4. For live video, allow camera access under **Privacy & Security > Camera** and reopen Sniff if necessary.

## Windows 10 or 11

1. Download **Sniff-Windows.zip**. Right-click and select **Extract All**.
2. Open the extracted **Sniff** folder and double-click **Sniff.exe**. Keep all accompanying files in that folder.
3. Windows may flag an unknown publisher because this version is unsigned. Review **More info** and check with lab IT if blocked or unsure.

## Troubleshooting

- **Security warnings**. Compare your ZIP's SHA-256 checksum with the matching entry in [SHA256SUMS.txt](https://github.com/karimh97/Sniff/releases/latest/download/SHA256SUMS.txt). On Mac, type `shasum -a 256 ` in Terminal, drag in the ZIP and press Return. In Windows PowerShell use `Get-FileHash ` followed by the quoted ZIP path. A match confirms file integrity only. Stop if the values differ, the app is damaged or malware is detected. Follow your institution's IT policy on managed computers.
- **Camera missing**. Close other camera apps, reconnect the USB device, check camera permissions and restart Sniff. On Windows, allow desktop apps to access the camera in Settings. You can still use **No video**.
- **Missing results**. Check **Data location** and choose a writable folder. Save from Results before starting another trial. Camera recording saves separately.

[Run your first practice trial](README.md#try-a-30-second-trial)

## Updates

Squeak 1.0 users should install Sniff once using the steps above. Sniff remembers previous settings and selected folders. The default is **Documents/Sniff Data** unless **Documents/Squeak Data** already exists. Existing CSV exports retain the `squeak_version` column for compatibility.

Sniff checks GitHub for stable releases after launch. No experiment data is sent. On Setup, choose **View release**, **Remind me later** or **Skip this version**. **Help > Check for Updates** also shows skipped releases. You can score offline.

Between experiments, quit the app and install the new download. Replace the app on Mac or the complete application folder on Windows. Keep data outside the application folder and back it up before updating.
