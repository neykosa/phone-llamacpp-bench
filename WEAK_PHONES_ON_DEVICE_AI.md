# If your app runs an AI model on the phone, what happens on phones too weak to run it?

Unless you plan for it, the model fails to load, answers too slowly, or Android closes the process part-way through a task. The user sees a broken app. This is how Neykosa would plan for it. Our approach is a small open model taught only your app's tasks, running on your users' own phones.

**Short answer:** make the task work without the model first. Then let each phone earn the AI feature by loading the model and finishing a real answer. When a phone fails that test, switch the feature off, say so in plain words, and keep the rest of the app working. Use a cloud fallback only if you are allowed to send that data and the user has a connection.

## Why a check of total RAM is not enough

A RAM rule is a useful first filter. It cannot tell you what is free while your app is open, and some Android signals mean less than their names suggest:

| Signal | What Android's documentation says | What that means for you |
|---|---|---|
| [`isLowRamDevice()`](https://developer.android.com/reference/android/app/ActivityManager#isLowRamDevice()) | The device's configuration decides it, and it is generally meant for phones with very little RAM | `false` does not mean a language model will fit |
| [`availMem`](https://developer.android.com/reference/android/app/ActivityManager.MemoryInfo#availMem) | Not to be considered absolute, because much of it is in use and needed for the system to run well | Do not plan to fill it. Read `threshold` and `lowMemory` beside it |
| [Play Console RAM rules](https://support.google.com/googleplay/android-developer/answer/7353455?hl=en) | Based on the device's total memory. Excluded devices cannot see or install the app on Google Play | You block the whole app, not only the AI feature |

## Let the phone prove it

Run this after install, on the phone itself, before you show the AI feature as ready.

- **Before downloading the model:** check free storage, total memory and `lowMemory`. Skip the download on phones you already know will fail.
- **Before loading it:** save a small marker to disk that says a load has started, with the model version.
- **While it runs:** give it a real task from your app, at the context length your users reach. Time several answers, not only the first.
- **After it finishes:** replace the marker with a pass, and store the time it took.
- **At the next launch:** if the marker still says started, the last attempt never finished. Do not load the model again automatically. Show the version of the screen that works without it.

The marker matters because a process that Android kills has no chance to report its own failure.

**Test again** when the model, the app or the Android version changes. Keep watching after a pass too: a phone that passed on a quiet morning can fail with the camera and a call open.

## The crash report that hides the cause

Android can tell you why your process died, through [`getHistoricalProcessExitReasons()`](https://developer.android.com/reference/android/app/ActivityManager#getHistoricalProcessExitReasons(java.lang.String,%20int,%20int)). One of the reasons is `REASON_LOW_MEMORY`.

Not every phone supports that report. On a phone that does not, Android's documentation says a kill under memory pressure comes back as `REASON_SIGNALED` with the status `SIGKILL`. Call [`isLowMemoryKillReportSupported()`](https://developer.android.com/reference/android/app/ActivityManager#isLowMemoryKillReportSupported()) and record the answer beside each exit reason. Without it, memory kills can look like unexplained signals in your crash data.

## What the user gets when the test fails

| Choice | Keeps working offline? | What to settle first |
|---|---|---|
| The same task by hand: a form, a search, a list | Yes, if the app already stores its data on the phone | Whether the task can be finished with no AI at all |
| A smaller model, or a shorter context | Yes | Run your accuracy test again on exactly what you ship |
| A cloud model | No | Whether this data may leave the phone, and what the user has been told |
| No AI feature on this phone | The rest of the app does | The words on the screen |

The cloud row needs care. If you chose an on-device model because the data is sensitive or the signal is poor, a silent cloud fallback removes that protection for the people with the cheapest phones.

A message you can adapt: *The assistant can't run on this phone. You can still fill in the form yourself, and nothing you have saved is lost.* Test that the second sentence is true before you ship it.

## One measured example, and its limits

These are our own figures, for one model on one phone model: a Galaxy A05s with 4 GB of RAM. Layer FTL means they were measured on a real phone in Firebase Test Lab.

- **Memory:** 673 MB of model memory in a whole-app run of a test build, for a model file of 489 MB. Layer FTL. The file size alone would have been the wrong number to plan with. The run's conditions are in [how much RAM an offline LLM needs on a low-end Android phone](./LLM_RAM_LOW_END_ANDROID.md).
- **Speed:** in a separate llama-bench run, writing fell from 14.82 tok/s at d0 to 11.02 tok/s at d768, network not controlled. Layer FTL. `d0` is an empty context and `d768` is one that already holds text. A speed test on an empty context flatters the phone.

This is not a minimum specification. We have no figure for the weakest phone that can run this model, and these rows say nothing about another phone. Your pass mark has to come from your own model, your own app and the phones your users carry.

## Decide these before you build

- Which task must still be finished when the model is off?
- How long may a user wait for an answer before the form is faster?
- Which is the cheapest phone your users carry, and do you have one on your desk?
- What share of users may end up without the AI feature before the plan changes?

Count that last share from the test results on real phones, and not from a list of phone models.

For a field app, our [offline AI feasibility worksheet](https://neykosa.com/feasibility/?utm_source=github&utm_medium=repo&utm_campaign=weak_phones) asks which phone in your fleet has the least memory, and what to check on it.

Building an app whose users carry low-cost phones? [Send us](https://neykosa.com/partners/?utm_source=github&utm_medium=repo&utm_campaign=weak_phones) one task and the cheapest phone it has to run on. We are looking for design partners.

Team Neykosa · [neykosa.com](https://neykosa.com/?utm_source=github&utm_medium=repo&utm_campaign=weak_phones)
