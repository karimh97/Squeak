# Installing Squeak

Start with the [download links on the main page](README.md#download-squeak). If you're on the [Releases page](https://github.com/karimh97/Squeak/releases/latest), look under **Assets** for a ZIP with Squeak and your operating system in the name. You can ignore the source code files.

## Mac

1. Open **Apple menu > About This Mac**. If you see an Apple M-series chip, download **Apple Silicon**. If you see an Intel processor, download **Intel**.
2. Double-click the ZIP, drag **Squeak.app** into **Applications** and open it from there.

### What if Apple can't verify Squeak?

I haven't signed or notarized this version with Apple yet, so macOS may block it the first time you try to open it.

If you're using a university computer, check with your IT team before making an exception. On your own Mac, only proceed if you trust the source and have [checked the download](#checking-the-download).

Dismiss the warning and open **System Settings > Privacy & Security**. Scroll down to **Security**, find Squeak and click **Open Anyway**. Confirm when prompted. [Apple's guide](https://support.apple.com/en-us/102445) shows where to find the button.

## Windows 10 or 11

1. Right-click **Squeak-Windows.zip** and choose **Extract All**.
2. Open the extracted **Squeak** folder and double-click **Squeak.exe**.

Keep the other files in the folder with the app. If you want Squeak on your desktop, make a shortcut to **Squeak.exe**.

Windows may show an unknown publisher warning because this version is unsigned. Click **More info** to see the details. If Windows blocks the app or you're unsure, check with your lab's IT team.

## Checking the download

If your computer reports malware or says the app is damaged, stop and contact IT.

To check that your ZIP matches the one I published, find your version on the [Releases page](https://github.com/karimh97/Squeak/releases) and open **SHA256SUMS.txt** under **Assets**.

- On Mac, open Terminal, type `shasum -a 256`, add a space, drag the ZIP into the window and press Return.
- On Windows, open PowerShell and type `Get-FileHash` followed by a space and the ZIP's full path in quotes. Press Enter.

Compare the result with the long string beside your ZIP's filename. If they differ, don't open the file. A match tells you the file hasn't changed since I published it. It doesn't establish that the app is safe.

## My camera isn't showing up

Close any other app using the camera, reconnect it and reopen Squeak. On Mac, check **System Settings > Privacy & Security > Camera**. On Windows, check that desktop apps have camera access in Settings.

You can also [try scoring without a camera](README.md#try-a-30-second-trial).

## Where are my files?

Check **Data location** on the setup screen. The default is **Documents/Squeak Data**, but Squeak remembers any folder you choose. Make sure you can write to it.

Click **Quick save (both)** on the results screen before starting another trial. Recording a video saves the video separately. You still need to save your scores.

## Updates

If you're using Squeak 1.0 or Sniff 1.1.0, [download Squeak](README.md#download-squeak) once and follow the steps above. Your existing files stay where they are.

Squeak checks GitHub when it opens. It doesn't send any experiment data, and you can score offline. When an update comes out, you can **View release**, choose **Remind me later** or **Skip this version**. You can always find a skipped release under **Help > Check for Updates** on the setup screen.

I'd suggest updating between experiments. Back up your data, quit Squeak and replace the app in Applications on Mac or the whole Squeak application folder on Windows. Keep your study files outside that folder.
