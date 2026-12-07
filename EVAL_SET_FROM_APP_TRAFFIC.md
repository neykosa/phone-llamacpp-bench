# How to build an evaluation set from real app traffic to test a fine-tuned small model

Neykosa's frozen exam has 322 questions from 40 shops (layer EVAL). 16 of those 40 shops are QA-script traffic. If we called it an exam of real customer questions, we would be wrong, and the score would not warn you. So the first column to add to your own set is where each question came from.

**Short answer:** sample requests your app really received, remove personal data, label each one as customer or test traffic, and write down what a correct result is. Split by customer, freeze the test file before training, and grade every model with the same scorer. Then report the gap with an interval that resamples whole customers.

The speed rows in this repository cannot tell you whether an answer is right. This page covers that other half.

## Build the set, in this order

- **Sample by task, not only by volume.** List the jobs the model must do in your app. Draw requests for each, including the rare ones where a mistake is expensive. Keep the misspelt and half-finished messages: your users will send them again.
- **Remove personal data before anyone labels.** Replace names, phone numbers and account numbers with made-up values of the same shape. Use only traffic you are allowed to use for testing.
- **Label the source.** Mark each customer as `customer`, `qa_script`, `demo` or `staff`. If you cannot tell, write `unknown`. Do not guess.
- **Write the expected result, not a model's answer.** For an app task, that is usually the action and its fields: which tool, which item, what quantity. Add the cases where the right result is to ask a question or refuse.
- **Split by customer.** Put all of one customer's requests on one side. Otherwise the model can train on a customer's habits and phrasing, then meet them again in the test.
- **Freeze the test file before training.** Save its sha256 with the date. If a label turns out to be wrong, make a new version and score every model again.
- **Use one scorer for every model.** If two models were graded by different scorers, part of the gap may come from the scorers.

## One row, filled in

This row is made up to show the format. It is not customer data.

| Field | Example |
|---|---|
| `question_id` | `stock-a` |
| `customer` | `shop-a` |
| `source` | `customer` |
| `task` | `check_stock` |
| `message` | `blue pens kitne bache hai` |
| `expected_action` | `check_stock(item="blue pens")` |
| `must_not` | create a bill, or state a quantity the stock tool did not return |

The `must_not` field catches an answer that sounds right and does the wrong thing.

## Read the score without fooling yourself

**Resample customers, not questions.** Questions from one customer resemble each other. Treating them as independent usually makes the interval too narrow. Draw whole customers with replacement, recompute the gap between the two models, and repeat many times. The middle 95% of those gaps is an approximate interval. With only a few customers, do not trust it even if it looks narrow.

**Report it twice.** Give the result on all traffic, then on `customer` rows alone. If the lead shrinks or disappears in the second line, your test scripts may have been carrying it. Check the interval too: fewer customers usually make it wider.

**Name the model version.** A score belongs to the version that earned it. After retraining, run the exam again.

## Our own result, with its limits

| What to state | Neykosa's exam (layer EVAL) |
|---|---|
| Size | 322 questions, 40 shops |
| Source mix | 16 of the 40 exam shops are QA-script traffic |
| Comparison | our 0.6B model, v7, against its 8B teacher |
| Result | +13 pts for the 0.6B model over its 8B teacher (95% CI +4.0 to +24.4), shop-clustered |
| Where it was scored | on a server, not on a phone |
| Which model | v7, not the shipped v18 |
| Kept out of training | the real-message test split is frozen and never used for training; this is our policy, not a separate audit |

This page gives no separate score without the QA-script shops, so do not read the +13 pts as a result on customer traffic alone. The exam itself stays private. The same figures are on our [evidence page](https://neykosa.com/evidence/?utm_source=github&utm_medium=repo&utm_campaign=eval_set).

## What this exam cannot tell you

It does not measure speed, memory or behaviour on a phone. Those need a run on the device your users own. The [speed rows](https://github.com/neykosa/phone-llamacpp-bench) and the [benchmarks page](https://neykosa.com/benchmarks/?utm_source=github&utm_medium=repo&utm_campaign=eval_set) keep those measurements separate.

## Try it on one task

Pick one task in your app and fill in the table above for a handful of requests. If the expected result is hard to write down, post a made-up version of that row in a [dataset Discussion](https://huggingface.co/datasets/neykosa/phone-llamacpp-bench/discussions) and we will work through it with you there. Do not paste real customer messages.

Team Neykosa · [neykosa.com](https://neykosa.com/?utm_source=github&utm_medium=repo&utm_campaign=eval_set)
