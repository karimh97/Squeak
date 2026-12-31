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

- **Tracked session:** Each completed trial updates the master CSV and saves an individual CSV.
- **Single trial with an exploration target:** If the trial stops automatically, Squeak saves the individual CSV. Click **Append to master** once to add it to your master sheet.
- **Other single trials, including manual stops:** Click **Quick save (both)** once before leaving the results screen.

Video recordings are separate from your scores. To keep a figure of the exploration bouts, click **Export PDF** on the results screen.

## Updates

If you're using Squeak 1.0 or Sniff 1.1.0, [download Squeak](README.md#download-squeak) once and follow the steps above. Your existing files stay where they are.

Squeak checks GitHub when it opens. It doesn't send any experiment data, and you can score offline. When an update comes out, you can **View release**, choose **Remind me later** or **Skip this version**. You can always find a skipped release under **Help > Check for Updates** on the setup screen.

**View release** opens the download page. It doesn't install the update for you.

1. Finish your session first. Back up your data outside the app folder and quit Squeak.
2. Download the ZIP for your computer. On Mac, unzip it and replace **Squeak.app** in Applications. On Windows, extract the new ZIP into a fresh folder and open the new **Squeak.exe**. Update your desktop shortcut if it still points to the old folder.
3. Check **Help > About Squeak** for the version number. In 1.3.0, the app icon is a black rat investigating a small object.
4. Before scoring, check **Data location**, **Scoring mode** and **Trial end criteria**. Try a [practice trial](README.md#try-a-30-second-trial) first.
