# Seven questions to ask an on-device LLM vendor about low-end Android phones

A tokens-per-second number with no phone model code, runtime build or context depth tells a mobile lead very little. Send these seven questions to any vendor who says their LLM runs on a low-end Android phone. Team Neykosa's own answers are below each one, including where our test falls short.

Our numbers are Firebase Test Lab (FTL) measurements on one phone model, the Galaxy A05s. They come from two separate runs: a speed run, and a whole-app run of a test build. Each answer says which.

## Which exact phone?

**Ask for:** model code, chip, RAM and Android version. A retail name can cover more than one chip.

**Our answer:** Galaxy A05s SM-A057G, Snapdragon 680, 4 GB RAM, Android 15 (FTL, speed run).

**Where ours falls short:** that is one phone model. It says nothing about a phone with a MediaTek or Unisoc chip.

## Which model file?

**Ask for:** file name, parameter count, quantisation and size.

**Our answer:** `qwen3-0.6b-v18-Q6_K.gguf`, 0.6B parameters, Q6_K, 489 MB (FTL, speed run). The weights were taught one app's tasks and stay private, so an outside rerun uses the public Qwen3-0.6B file, which is a different model.

## Which runtime build and settings?

**Ask for:** the commit, the thread count and every setting that differs from the shipped app.

**Our answer:** llama.cpp `620d222` (armv8a), 4 threads, f16 KV cache, flash-attn 0, repack 0. This is the setting that shipped (FTL, speed run).

## At what context depth?

**Ask for:** speed with a filled context, not only an empty one. An app that keeps chat history is not writing at empty context.

**Our answer:** writing speed was 14.82 tok/s at depth 0 and 11.02 tok/s at depth 768, each the mean of three repetitions. The network was not controlled in this run (FTL, speed run).

## How long does a user wait for an answer?

**Ask for:** seconds from question to answer inside the whole app. Token speed is a different test.

**Our answer:** a stock answer took 4.25 s and a bill from a sentence took 5.76 s, in a test build in airplane mode (FTL, whole-app run).

**Where ours falls short:** the first chat turn in that run took 13.4 s, right after a print preview, and we have not yet explained it.

## How much memory does the model take?

**Ask for:** the figure, the counter used and whether the whole app was running.

**Our answer, inside the whole app:** the model's memory (PSS) was 673 MB in a test build (FTL, whole-app run).

**Our answer, speed run:** peak PSS was 744 MB (FTL). That peak covers the whole llama-bench run, which also tried settings we do not ship. It is a different measurement, so do not compare the two.

## What was not controlled or not measured?

**Ask for:** a list. Every result has gaps.

**Our answer:** the speed run's network state was not controlled, energy use was not measured, and neither run measures answer quality on the phone.

## Use it

Copy the seven headings into your next vendor email, and ask for the run file behind each number. To check ours, the speed rows are in [this repository](./a05s_shipped_setting.csv), and both runs are on [neykosa.com/benchmarks](https://neykosa.com/benchmarks/?utm_source=github&utm_medium=repo&utm_campaign=seven_questions).

The longer version is [on DEV](https://dev.to/neykosa/tested-on-a-low-end-android-phone-not-a-flagship-seven-questions-to-ask-an-on-device-llm-vendor-3b7c).

Team Neykosa · https://neykosa.com/
