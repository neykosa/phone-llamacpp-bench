# Neykosa phone benchmark: Qwen3 0.6B on a 4 GB Galaxy A05s, 14.8 tok/s at depth 0 and 11.0 tok/s at depth 768

llama-bench speed rows for Neykosa's private app-tuned Qwen3 0.6B model, quantised to Q6_K and run at the shipped setting, measured on a real 4 GB phone in Firebase Test Lab. **Layer FTL.** Writing falls from 14.82 tok/s at d0 to 11.02 tok/s at d768, so this page publishes both depths. It also has a recipe and a script for adding your own phone's row.

This repository is a mirror of the Hugging Face dataset [neykosa/phone-llamacpp-bench](https://huggingface.co/datasets/neykosa/phone-llamacpp-bench), which stays the home for submissions. The files here are the same: the data file, the script, the checklist, the evaluation-set guide, the RAM guide and the weak-phone guide. Contributions use a public comparison model and remain separate from our private-model results.

## Measured rows — FTL

Source run: `ftl_raw_a05s_v18q6_fa_kv_20261026.json`.

The shipped setting: f16 KV, flash-attn 0, repack 0. Values are the mean and standard deviation of three llama-bench repetitions.

| Test | Context depth | Mean tok/s | Standard deviation, tok/s |
|---|---|---|---|
| pp128 — prompt reading | d0 | 25.45 | 1.35 |
| tg64 — writing | d0 | 14.82 | 0.16 |
| pp128 — prompt reading | d768 | 20.33 | 0.07 |
| tg64 — writing | d768 | 11.02 | 0.01 |

Network not controlled (not airplane mode): the bench harness does not set or record the network state. Peak PSS 744 MB for that run. That peak covers the whole llama-bench run, which also tried settings we do not ship. For what it means beside a model file and a whole-app run, see [how much RAM an offline LLM needs on a low-end Android phone](./LLM_RAM_LOW_END_ANDROID.md).

**Bench run conditions — FTL:** Galaxy A05s SM-A057G, Snapdragon 680 'bengal', 4 GB, Android 15; llama.cpp 620d222 (armv8a); qwen3-0.6b-v18-Q6_K.gguf 489 MB; 4 threads; f16 KV, flash-attn 0, repack 0; llama-bench -r 3 (mean of 3); thermal_status 0, battery 31 °C at start.

## Can a 4 GB phone run the assistant in a field app with no signal?

The model part of the answer is in these rows. On a 4 GB Galaxy A05s with a Snapdragon 680, llama-bench measured this model writing at 14.82 tok/s at d0 and 11.02 tok/s at d768, with peak PSS 744 MB for that run; the network was not controlled (not set or recorded). Layer FTL. These rows do not show offline use.

That gap matters for teams whose officers work in villages with no signal, such as loan collection apps. Whether a whole app keeps working when the signal drops is a separate test with its own conditions, and the saved record still has to be correct. We have no build for a collection app. To scope that test on your own phones, use our [offline AI feasibility worksheet for field apps](https://neykosa.com/feasibility/?utm_source=github&utm_medium=repo&utm_campaign=phone_bench): six questions, each beside evidence from our first build.

## Where this benchmark falls short

- **One phone model.** These rows say nothing about another phone.
- **You cannot rerun our model.** The measured weights are private. The recipe below uses the public checkpoint, so your numbers describe a different model.
- **Network not controlled.** Do not read these rows as an airplane-mode result.
- **Context costs speed.** See the d0 and d768 rows above: a d0 number alone flatters an app that carries chat history.
- **The noisiest row.** pp128 at d0 has the widest spread, sd 1.35.
- **Not in this dataset.** Answer quality and whole-app response times. Energy use was not measured. Answer quality needs its own test: [how to build an evaluation set from real app traffic](./EVAL_SET_FROM_APP_TRAFFIC.md).
- **Phones that cannot run it.** This dataset has no row from a phone that failed. For planning that case, see [what happens on phones too weak to run the model](./WEAK_PHONES_ON_DEVICE_AI.md).

## Further reading

- [Seven questions to ask an on-device LLM vendor about low-end Android phones](./SEVEN_QUESTIONS_ON_DEVICE_LLM.md): what to ask for, with our own answers and where our test falls short.
- [Benchmarks page](https://neykosa.com/benchmarks/?utm_source=github&utm_medium=repo&utm_campaign=phone_bench): the whole-app run of a test build, with its own conditions and limits.
- [Can a small language model run on a budget Android phone with 4 GB RAM?](https://neykosa.com/learn/small-model-4gb-android/?utm_source=github&utm_medium=repo&utm_campaign=phone_bench): a plain-language reading.
- [LLM on a 4 GB budget Android phone (Galaxy A05s): Neykosa measured speed and whole-app latency](https://dev.to/neykosa/llm-on-a-4-gb-budget-android-phone-galaxy-a05s-neykosa-measured-speed-and-whole-app-latency-26p1) on DEV: these speed rows beside the separate whole-app run of a test build, each with its own conditions.

## Data file

[`a05s_shipped_setting.csv`](./a05s_shipped_setting.csv) contains the four shipped-setting rows above, their means and standard deviations, the FTL layer tag and the source run filename.

The same source file also measured flash-attn on, q8_0 KV and weight repack on. Those settings are excluded from this dataset.

This is a speed-measurement dataset: no weights, prompts, answers or user data. The measured model was taught one app's tasks. Shipped weights and customer data remain private; we publish measured results, method write-ups and synthetic-data examples.

## Before you start

You need:

- A computer with `adb` (Android platform tools) and a USB cable.
- An Android phone with an arm64 processor and USB debugging switched on in Developer options.
- `llama-bench` built for Android arm64 from llama.cpp commit `620d222`. llama.cpp's own guide covers the build: [Cross-compile CLI using Android NDK](https://github.com/ggml-org/llama.cpp/blob/620d222/docs/android.md#cross-compile-cli-using-android-ndk). Add `-DBUILD_SHARED_LIBS=OFF` to the guide's first `cmake` command. Without it, `llama-bench` is split into several `.so` library files that the push command below does not send, and it will not start on the phone. If your build fails, a note on where helps the next person.
- Free phone storage for the model file, and Python on your computer for `bench_row.py`.

This recipe times the model from the phone's shell over `adb`. It does not show how to embed llama.cpp inside an app.

## Run the public comparison model

The measured tuned weights are private, so use a public file for your contribution: [`Qwen3-0.6B-Q6_K.gguf`](https://huggingface.co/unsloth/Qwen3-0.6B-GGUF/blob/main/Qwen3-0.6B-Q6_K.gguf), a community quantisation of `Qwen/Qwen3-0.6B`. Matching the benchmark settings does not reproduce our private model. Nothing needs converting.

Build `llama-bench` for Android arm64 from llama.cpp commit `620d222` with `-DBUILD_SHARED_LIBS=OFF`. Copy `build-android/bin/llama-bench` into the folder that holds the model file. Then, from that folder on your computer:

```sh
adb push llama-bench Qwen3-0.6B-Q6_K.gguf /data/local/tmp/
adb shell 'cd /data/local/tmp && chmod +x llama-bench && PP=pp128 TG=tg64 && ./llama-bench -m Qwen3-0.6B-Q6_K.gguf -t 4 -r 3 -p ${PP#pp} -n ${TG#tg} -ctk f16 -ctv f16 -fa 0 --repack 0 -d 0,768 -o json' > run.json
```

`PP` and `TG` hold the two test names; `${PP#pp}` and `${TG#tg}` give the `-p` and `-n` lengths. Keep `--repack 0` to match the shipped setting. The requested tests are pp128 and tg64 at depths 0 and 768.

We did not run the `adb` steps or time a phone with this public file for this card, so tell us where the recipe breaks.

## Submit your phone's result

[`bench_row.py`](./bench_row.py) turns the output into a block to paste. It reads your local file, prints to the screen and sends nothing anywhere:

```sh
python3 bench_row.py run.json
```

Open a [dataset Discussion](https://huggingface.co/datasets/neykosa/phone-llamacpp-bench/discussions) and paste that block. Fill in the phone and network lines, saying whether airplane mode was on, and leave `not recorded` for anything you did not capture.

A run that failed to load or slowed down partway counts too. Say what happened. If the recipe itself breaks before you get a result, a GitHub issue in this repository works too.

Submitted results will be labelled with their model file and `submitted_by`, and kept separate from Neykosa's FTL measurements.

No phone to run this on? The [on-device evidence checklist](./EVIDENCE_CHECKLIST.md) asks for one row from a public page or your own notes instead: the task, the device and the evidence still missing.

### What a complete submission looks like

Here is our own measured run in the block format `bench_row.py` prints. We filled it in by hand from the source run above: that file is a summary, not raw llama-bench output, so the script did not print this. Yours will show your phone, the public model file and your own numbers.

```text
Phone model, RAM, chip, Android version: Galaxy A05s SM-A057G, 4 GB, Snapdragon 680 'bengal', Android 15
Network state: not controlled (not airplane mode)
What went wrong, if anything: none
Model repository and revision: private Neykosa model, not published
Model file: qwen3-0.6b-v18-Q6_K.gguf
llama.cpp commit: 620d222
CPU as llama-bench reports it: not recorded
Settings: threads 4, type_k f16, type_v f16, flash_attn 0, repack 0

| Test | Depth | Mean tok/s | Standard deviation, tok/s |
| --- | --- | --- | --- |
| pp128 | d0 | 25.45 | 1.35 |
| tg64 | d0 | 14.82 | 0.16 |
| pp128 | d768 | 20.33 | 0.07 |
| tg64 | d768 | 11.02 | 0.01 |
```

How to read each line:

- **Phone line.** Give the exact model code from Settings > About phone: one retail name can cover different chips.
- **Network state.** Ours was not controlled, so we say so. Say whether airplane mode was on for yours.
- **What went wrong.** A crash, an out-of-memory stop or a slowdown partway is a result. Write it here.
- **Model repository and revision.** Yours names `unsloth/Qwen3-0.6B-GGUF` and the commit you downloaded. That is a different model from ours, so your row is labelled separately.
- **CPU line.** Our summary file did not keep llama-bench's CPU string, so it reads `not recorded`. Leave any line you lack the same way.
- **Depth.** Keep both depths: context costs speed, as the rows above show.
- **Standard deviation.** The spread over three repetitions. Our widest is pp128 at d0, sd 1.35. If yours is much wider, say what else was running.

## Licences and notices

- Code (`bench_row.py`): MIT (see [LICENSE-CODE](./LICENSE-CODE)).
- Data files, guides, checklist and this README: CC BY 4.0 (see [LICENSE](./LICENSE)).
- Qwen3-0.6B base model: Apache-2.0, by the Qwen team.
- llama.cpp, including llama-bench and llama-quantize: MIT.

Team Neykosa · [neykosa.com](https://neykosa.com/?utm_source=github&utm_medium=repo&utm_campaign=phone_bench)
