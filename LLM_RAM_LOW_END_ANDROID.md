# How much RAM does an offline LLM need on a low-end Android phone?

Neykosa measured 673 MB of model memory in a test build, for a 0.6B model on a Galaxy A05s with 4 GB of RAM. The model file is 489 MB. If you had budgeted from the download size, your plan would have been too small.

**Short answer:** for our 0.6B model at 6-bit Q6_K, 673 MB, in one whole-app run of a test build on one 4 GB phone (layer FTL, Firebase Test Lab). Your own app and Android need room on top of that. We have not measured a minimum phone RAM, so treat this as one data point and measure your own app on the cheapest phone your users carry.

## Three figures, and what each one is for

| Figure | Value | Where it comes from | Use it to |
|---|---|---|---|
| Model size | 489 MB | the file, `qwen3-0.6b-v18-Q6_K.gguf` | plan the download and storage |
| Model memory | 673 MB | whole-app run: Galaxy A05s, Snapdragon 680, 4 GB, Android 15, airplane mode, run PASSED; test build of 31 Oct | see what the model took while the app was in use |
| Peak PSS | 744 MB | a separate llama-bench run on the same phone model; network not controlled | see the highest memory reading of a benchmark that tried several settings |

All three are layer FTL. The two memory figures come from different runs, so do not subtract one from the other. The benchmark also covered settings we do not ship, so 744 MB is the peak for that whole run and not for the shipped setting alone. No later merged build has passed a whole-app run yet.

PSS is proportional set size: the memory a process uses, with shared pages split between the processes that share them. Android's own guide to [`dumpsys`](https://developer.android.com/tools/dumpsys#meminfo) explains it and says it can be compared with the phone's total available RAM.

## Measure it in your own app

You need the phone, a USB cable and `adb`. Use a test build with the model inside it.

**Before the model loads**, open your app on its heaviest screen and take both readings:

```sh
adb shell cat /proc/meminfo
adb shell dumpsys meminfo your.app.package
```

In the first, `MemAvailable` is the system's estimate of what can still be used. In the second, read the `TOTAL` line for PSS.

**While the model is writing an answer**, take both again. A reading at launch can miss memory that is only used once the model starts working. If your model runs in its own process, pass that process's id to `dumpsys meminfo` as well.

**Then do what your users do.** Open the camera, take a call, and come back. Check whether your app and the model are still loaded, or whether Android closed them and the user has to wait again.

## Write down five things beside the number

- the exact phone model and Android version
- the model file and its quantisation
- the context length and the KV cache type
- what the app was doing when you took the reading
- whether it was the app's process, the model's process or both

The KV cache is there because it grows with the context length you allocate. A short test prompt with a small context can look fine on a phone where your real setting does not.

## What these figures do not show

They come from one phone model. They do not show free RAM during the run, what your app will use, or whether the answers are right. Energy use was not measured. For speed on the same phone model, see the [benchmark rows](https://github.com/neykosa/phone-llamacpp-bench).

The whole-app run of that test build is written up in [Can a small language model run on a budget Android phone with 4 GB RAM?](https://neykosa.com/learn/small-model-4gb-android/?utm_source=github&utm_medium=repo&utm_campaign=llm_ram)

## If the model does not fit

Find out which reading broke the budget before you change the model. If your app's own screen was already heavy, a smaller model may not save it. If the model was the larger part, try a shorter context first, because that keeps the same weights. After that, try a smaller file, and run your accuracy test again on that file.

Planning this for an app that handles data you cannot send to a cloud AI? [Send us](https://neykosa.com/partners/?utm_source=github&utm_medium=repo&utm_campaign=llm_ram) one task and the cheapest phone your users carry. We are looking for design partners.

Team Neykosa · [neykosa.com](https://neykosa.com/?utm_source=github&utm_medium=repo&utm_campaign=llm_ram)
