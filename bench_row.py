#!/usr/bin/env python3
'''Turn llama-bench JSON into a block to paste in a dataset Discussion.

usage: python3 bench_row.py run.json

Reads one local file and prints to the screen. It sends nothing anywhere.
Fill in what it cannot see, or leave `not recorded`.
'''
import json
import re
import sys

MISSING = (
    'Phone model, RAM, chip, Android version: not recorded',
    'Network state: not recorded',
    'What went wrong, if anything: not recorded',
    'Model repository and revision: not recorded',
)
HEAD = (
    'Model file: {model_filename}',
    'llama.cpp commit: {build_commit}',
    'CPU as llama-bench reports it: {cpu_info}',
    'Settings: threads {n_threads}, type_k {type_k}, type_v {type_v}, flash_attn {flash_attn}, repack {repack}',
    '',
    '| Test | Depth | Mean tok/s | Standard deviation, tok/s |',
    '| --- | --- | --- | --- |',
)


def load(path):
    with open(path, encoding='utf-8', errors='replace') as handle:
        text = handle.read()
    start = re.search(r'\[\s*\{', text)  # adb can mix log lines into the output
    if not start:
        sys.exit(path + ': no llama-bench JSON found. Did the run finish? Paste what happened instead.')
    try:
        rows, _ = json.JSONDecoder().raw_decode(text, start.start())
    except ValueError:
        sys.exit(path + ': the JSON is cut off. Did the run finish? Paste what happened instead.')
    return rows


def main():
    try:
        _, path = sys.argv
    except ValueError:
        sys.exit(__doc__)
    rows = load(path)
    print('\n'.join(MISSING))
    print('\n'.join(line.format(**rows[0]) for line in HEAD))
    for row in rows:
        test = 'pp{n_prompt}' if row['n_prompt'] else 'tg{n_gen}'
        line = '| ' + test + ' | d{n_depth} | {avg_ts:.2f} | {stddev_ts:.2f} |'
        print(line.format(**row))


if __name__ == '__main__':
    main()
