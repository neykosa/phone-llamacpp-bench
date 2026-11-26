# On-device evidence: include the first turn

Our whole-app test recorded a 4.25 s offline stock answer. Its 13.4 s first turn is still unexplained. Both timings are from Neykosa's FTL run on a real Galaxy A05s in airplane mode, using the test build of 31 Oct 2026.

The answer time alone does not explain the first-turn delay. This checklist helps you record what you know about one app task on one device—and what you still need before shipping.

Fill it in from existing measurements, a public page or your own notes. No new benchmark run is needed.

## The six fields

| Field | What to write | If you do not have it |
| --- | --- | --- |
| Task | The one job the AI does in the app, in a user's words | Required |
| Device | Exact phone model code, RAM, chip, OS version | `not recorded` |
| Model and runtime | Model file, precision, runtime and its commit | `not recorded` |
| Network state | Airplane mode on, off, or not controlled | `not recorded` |
| Measurement and source | What was measured, its value and layer, and the source file or public URL | `none yet` |
| Missing evidence | One unanswered question you need resolved before shipping | Required |

Use the [blank CSV](./evidence_checklist_blank.csv).

## Worked example: Neykosa's own measurement

This is our lab-tested whole-app run on a real phone: FTL layer, test build of 31 Oct 2026. It is not an outside result.

| Field | Our row |
| --- | --- |
| Task | Answer a stock question inside the app, offline |
| Device | Galaxy A05s, 4 GB, Snapdragon 680, Android 15. Exact model code: not recorded in this row. |
| Model and runtime | 0.6B model, 6-bit Q6_K, llama.cpp, 4 CPU cores. Model filename and runtime commit: not recorded in this whole-app row. |
| Network state | Airplane mode |
| Measurement and source | Stock answer, offline: 4.25 s (FTL, whole-app run, test build). Source run: `ftl_final_whole_app_a05s_26efc64a1_20261031.json`. |
| Missing evidence | The first turn of that run took 13.4 s, right after a print preview. What causes that delay is still open. |

The dataset card's speed measurements come from a separate FTL benchmark on the same phone, with the network not controlled (not airplane mode). Keep those measurements separate from this whole-app run.

## Contribute one row

Post one filled-in row in a [dataset Discussion](https://huggingface.co/datasets/neykosa/phone-llamacpp-bench/discussions) for an on-device AI feature you are evaluating. Include the task, target device and one unresolved question. Use `not recorded` where evidence is missing.

Share only public sources or your own measurements, with no user data. Contributions will remain attributed to their contributors and separate from Neykosa's measurements.

Team Neykosa · [neykosa.com](https://neykosa.com/open-research/?utm_source=huggingface&utm_medium=dataset&utm_campaign=evidence_checklist)
