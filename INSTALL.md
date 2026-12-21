# Install Squeak

[Download for your computer](README.md#download-squeak) or open [Releases](https://github.com/karimh97/Squeak/releases/latest) and expand **Assets**. Choose the app ZIP for your computer. No account or Python installation is needed.

## Mac

1. Open **Apple menu > About This Mac**. Choose **Apple Silicon** for an Apple M-series chip or **Intel** for an Intel processor.
2. Double-click the downloaded ZIP. Drag **Squeak.app** to **Applications** and open it there.
3. This build has no Apple Developer ID signature or notarization. If Apple cannot verify it, dismiss the alert. Only if you trust the source and have verified the download, go to **System Settings > Privacy & Security > Security**, find Squeak, select **Open Anyway** and confirm. See [Apple's guidance](https://support.apple.com/en-us/102445).
4. For live video, allow camera access under **Privacy & Security > Camera** and reopen Squeak if necessary.

## Windows 10 or 11

1. Download **Squeak-Windows.zip**. Right-click and select **Extract All**.
2. Open the extracted **Squeak** folder and double-click **Squeak.exe**. Keep all accompanying files in that folder.
3. Windows may flag an unknown publisher because this version is unsigned. Review **More info** and check with lab IT if blocked or unsure.

## Troubleshooting

- **Security warnings**. Compare your ZIP's SHA-256 checksum with the matching entry in [SHA256SUMS.txt](https://github.com/karimh97/Squeak/releases/latest/download/SHA256SUMS.txt). On Mac, type `shasum -a 256 ` in Terminal, drag in the ZIP and press Return. In Windows PowerShell use `Get-FileHash ` followed by the quoted ZIP path. A match confirms file integrity only. Stop if the values differ, the app is damaged or malware is detected. Follow your institution's IT policy on managed computers.
- **Camera missing**. Close other camera apps, reconnect the USB device, check camera permissions and restart Squeak. On Windows, allow desktop apps to access the camera in Settings. You can still use **No video**.
- **Missing results**. Check **Data location** and choose a writable folder. Save from Results before starting another trial. Camera recording saves separately.

[Run your first practice trial](README.md#try-a-30-second-trial)

## Updates

If you use Squeak 1.0 or Sniff 1.1.0, download Squeak once using the steps above. Your existing files stay in place. Squeak remembers your selected data folder and defaults to **Documents/Squeak Data**. Check **Data location** before scoring.

Squeak checks GitHub for stable releases after launch. No experiment data is sent. On Setup, choose **View release**, **Remind me later** or **Skip this version**. **Help > Check for Updates** also shows skipped releases. You can score offline.

Between experiments, quit the app and install the new download. Replace the app on Mac or the complete application folder on Windows. Keep data outside the application folder and back it up before updating.
