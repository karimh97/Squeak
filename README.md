<p align="center"><img src="build_assets/squeak_logo.png" width="420" alt="Squeak"></p>

# Squeak

Squeak helps researchers manually time rodent object exploration during Novel Object Recognition, Y-maze and related tasks. Score by watching the animal directly, using a live USB camera or playing a video file. The observer decides when exploration starts and stops.

## Download Squeak

**No GitHub account or Python required.** Choose one ZIP below. Skip the green Code button and the source code archives.

| Computer | Download |
| --- | --- |
| Mac with Apple M-series chip | [Download for Apple Silicon](https://github.com/karimh97/Squeak/releases/latest/download/Squeak-macOS-Apple-Silicon.zip) |
| Mac with Intel processor | [Download for Intel Mac](https://github.com/karimh97/Squeak/releases/latest/download/Squeak-macOS-Intel.zip) |
| Windows 10 or 11 | [Download for Windows](https://github.com/karimh97/Squeak/releases/latest/download/Squeak-Windows.zip) |

**Mac** · Double-click the ZIP, drag **Squeak.app** into Applications and open it there. Check Apple menu > About This Mac to identify your chip.

**Windows** · Right-click the ZIP, choose **Extract All**, then open **Squeak.exe** inside the extracted folder. Keep the folder together.

These builds are unsigned and may trigger a security warning. See the [installation and troubleshooting guide](INSTALL.md) for first launch, camera permissions and updates.

Upgrading from Squeak 1.0? Download Squeak manually once. Your existing files stay in place. Confirm **Data location** before starting.

## Try a 30-second trial

1. Select **Test**, enter `Demo01` as the animal ID and `Practice` as the session. Change the duration to **0 min 30 s**.
2. Select **No video (live observation)**. Under **Data location**, choose a separate practice folder. Leave Familiar assigned to **1** and Novel to **2**.
3. Click **Start trial** to open scoring. Click **Start** when observation begins.
4. Press **1** once, wait about five seconds and press **1** again. Repeat with **2** for about ten seconds. The active timer lights up. Tap each key once per transition.
5. Let the clock finish. On Results, expect one bout per object and roughly 15 seconds of total exploration. Click **Quick save (both)** once and check for a trial CSV and a session master CSV before leaving Results.

![Squeak scoring a familiar object during a practice trial](docs/squeak-scoring.png)

## Set up an experiment

Choose a template first, then adjust the duration, identifiers, object names and keys. Sample defaults to 5 minutes, Reactivation to 3, Test to 10 and Y-maze to 5. **Custom** lets you specify your own setup. Use **Add object** and give each object a distinct name and key. Select your study folder after practicing.

![Squeak setup showing the Test template, data folder and video choices](docs/squeak-setup.png)

| Observation method | Setup |
| --- | --- |
| Direct observation | Choose **No video** for large timers. |
| USB camera | Connect the camera before launching, choose **Webcam** and select the device. Check the preview. To save video, enable **Record camera video with trial**, click **Start + Record** on the scoring screen and check for **REC**. |
| Existing recording | Choose **Video file**, click **Browse** and select the file. Playback starts with the scoring clock. |

**Space** pauses or resumes scoring. Pausing closes active bouts. Start a new bout if exploration continues after resuming. File playback pauses with scoring. Live camera recording continues through pauses. **Stop** ends the trial early.

## Find your results

The trial CSV includes metadata, a per-object summary and a timestamped event log. Quick save also appends a row to the session master CSV. Recordings go into the **Videos** subfolder as MP4 or AVI. Check that a practice recording plays back before using a new camera for research.

For two objects with nonzero total exploration, the discrimination index is `(second - first) / (second + first)` using exploration times. Put Familiar first and Novel second for a positive value when Novel receives more exploration.

## Cite Squeak

Please cite **Karim Abouelnaga** when using Squeak in research, presentations or publications. Include the version used.

> Abouelnaga, K. (2026). *Squeak: A desktop app for manual scoring of rodent object exploration* (Version 1.1.1) [Computer software]. https://github.com/karimh97/Squeak/releases/tag/v1.1.1

[Updates](INSTALL.md#updates) · [Report an issue](https://github.com/karimh97/Squeak/issues) · [Developer guide](docs/DEVELOPMENT.md) · [MIT license](LICENSE)
