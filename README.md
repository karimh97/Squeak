<p align="center"><img src="build_assets/squeak_logo.png" width="420" alt="Squeak"></p>

# Squeak

I made Squeak for our lab to score how long rats and mice spend exploring each object during an object recognition task. I wanted to be able to keep my eyes on the animal and do the scoring with one hand.

For example, when a rat starts exploring the familiar object, I press **1**. When it stops, I press **1** again. I do the same with **2** for the novel object. Squeak keeps track of the time and the number of visits to each object.

You can also hold the key during exploration and release it when the animal moves away. You can score live or from a recording. Either way, you decide what counts as exploration.

## Download Squeak

You don't need a GitHub account or Python. Just download the ZIP for your computer.

| Computer | Download |
| --- | --- |
| Mac with an M-series chip | [Mac (Apple Silicon)](https://github.com/karimh97/Squeak/releases/latest/download/Squeak-macOS-Apple-Silicon.zip) |
| Mac with an Intel processor | [Mac (Intel)](https://github.com/karimh97/Squeak/releases/latest/download/Squeak-macOS-Intel.zip) |
| Windows 10 or 11 | [Windows](https://github.com/karimh97/Squeak/releases/latest/download/Squeak-Windows.zip) |

On a **Mac**, double-click the ZIP and drag **Squeak.app** into Applications. If you're unsure which Mac you have, check **Apple menu > About This Mac**.

On **Windows**, right-click the ZIP, choose **Extract All**, then open **Squeak.exe** from inside the extracted folder. Keep the whole folder together.

**Already using Squeak?** Open it while online and choose **View release** when prompted. If you don't see the prompt, try **Help > Check for Updates** from setup. [How to replace the old version](INSTALL.md#updates)

Squeak is currently unsigned, so you may see a warning the first time you open it. I've included [instructions for Mac and Windows](INSTALL.md) if you get stuck.

## Try a 30-second trial

Before you score your first animal, I'd suggest doing a quick run without a camera so you can see what gets saved.

1. Choose **Test**. Enter `Demo01` for the animal ID and `Practice` for the session. Set the timer to **0 min 30 s**.
2. Choose **No video (live observation)** and **Toggle to score**. Leave **Stop at exploration target** unchecked and pick a practice folder under **Data location**.
3. Click **Start trial**. This takes you to the scoring screen. The clock starts when you click **Start**.
4. Tap **1**, wait about five seconds, then tap **1** again. Do the same with **2** for ten seconds. You don't have to hold either key down.
5. Let the trial finish. You should see one bout for each object and about 15 seconds of exploration in total. Click **Quick save (both)** once before leaving the results screen.

![The Familiar timer running while the Novel timer is stopped](docs/squeak-scoring.png)

## Setting up your own trials

I set the defaults to match the timing we use in the lab. **Sample** is 5 minutes, **Reactivation** is 3 minutes and **Test** is 10 minutes. There's also a 5-minute **Y-maze** template.

Pick a template first, then change the duration, object names and keys to fit your protocol. For more than two objects, click **Add object** and give each one its own name and key.

One thing to double-check after the practice run is **Data location**. Squeak remembers the last folder you picked.

![Trial setup with the Test template selected](docs/squeak-setup.png)

### Scoring live or from video

If you're watching the animal directly, choose **No video**. That leaves more room on screen for the timers.

For a **USB camera**, plug it in before opening Squeak. Choose **Webcam**, select your camera and check the preview. To keep a recording, tick **Record camera video with trial** and click **Start + Record**. Look for **REC** and play back a short test recording before your first session.

If you've already recorded the trial, choose **Video file** and click **Browse**. The video starts with the trial clock.

Press **Space** to pause or resume. Pausing ends any active bout. Start a new bout if exploration continues when you resume. A video file pauses with the clock. A live camera keeps recording through the pause. Use **Stop** to end a trial early.

### Scoring modes and the timeline

Under **Objects to score**, choose **Toggle to score** to tap once to start a bout and again to end it. With **Hold to score**, hold the object's key during exploration and release it when the animal moves away. Pausing or switching away from Squeak ends a held bout. Press the key again when you're ready to score.

Each row of the timeline shows one object. Hover over a bar for the start, end and duration of that bout. Click **Event log** to see the timestamps instead. On the results screen, **Export PDF** saves the timeline as a vector figure.

### Ending a trial at an exploration target

For a sample trial that ends after 3 minutes or 30 seconds of exploration, set the clock to **3 min 0 s**, check **Stop at exploration target**, and enter **30 s**. Whichever limit comes first ends the trial and stops video recording.

- **Combined across objects** adds up the object timers. For example, 18 seconds on A and 12 on B reaches 30 seconds. If you score two objects at once, both timers count.
- **Any one object** stops when the first object reaches 30 seconds.
- **Every object** waits until all objects have at least 30 seconds each. You can keep scoring an object after it reaches 30 seconds.

The target adds up separate bouts. **Open-ended** removes the time limit only. Choosing a new template turns the exploration target off.

With a target enabled, an automatic stop saves the individual CSV in **Data location**. Use **Append to master** to add it to a master sheet. In a tracked session both files are saved automatically. The CSV records the scoring mode, limits, rule and reason the trial ended.

## Tracking a session

You can track your progress through any session, whether it's Sample, Reactivation, Choice, or something else. The tracker counts how many animals you've scored. It doesn't change your trial settings.

1. Choose your **Data location** and enter a name under **Session**.
2. Click **Track session** and enter the number of animals you plan to score.
3. Enter the first animal's ID and score the trial as usual. Squeak saves the results and updates the progress bar at the top of the screen.
4. Click **Next animal** and enter the next ID. Each ID can be used once per session.

If you end a trial early with **Stop**, it counts toward your total and is marked `manual` in the CSV. To discard a trial and try again, use **Back** instead.

Click **Save and finish session** when you're done, even if you ran fewer animals than planned. You'll see the folder containing `master.csv` and a numbered CSV for each animal. **Save CSV copy** puts those files in another location without copying the videos.

You can close Squeak without losing previously saved trials, but you can't resume the tracker after closing the app.

## What gets saved?

**Quick save (both)** writes a CSV for the individual trial and adds one row to the session's master CSV. The trial file includes the start and stop times for each bout, which is useful if you want to go back and check a score. Camera recordings are saved separately in the **Videos** folder as MP4 or AVI files.

For Novel Object Recognition, put **Familiar first** and **Novel second**. With that order, Squeak calculates the discrimination index as

```
(novel time - familiar time) / (novel time + familiar time)
```

A positive score means more time with the novel object. Reversing the object order flips the sign. If neither object was explored, the index is undefined.

## Feedback

If something doesn't work in your lab, [let me know here](https://github.com/karimh97/Squeak/issues). It helps to include your operating system, Squeak version and what you were doing when it happened. Please leave animal IDs and other study details out of public screenshots.

## Cite Squeak

If you use Squeak in your research, I'd appreciate a citation. Please include the version you used.

> Abouelnaga, K. (2026). *Squeak: A desktop app for manual scoring of rodent object exploration* (Version 1.3.0) [Computer software]. https://github.com/karimh97/Squeak/releases/tag/v1.3.0

[Updates](INSTALL.md#updates) · [Developer guide](docs/DEVELOPMENT.md) · [MIT license](LICENSE)
