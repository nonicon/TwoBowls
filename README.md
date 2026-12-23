# TwoBowls

[![make.fun · u-nenkmaulana98-ops-one-sentence-the-text-message-you-3bfe30ad](https://make.fun/badge/u-nenkmaulana98-ops-one-sentence-the-text-message-you-3bfe30ad.svg)](https://make.fun/bounty/u-nenkmaulana98-ops-one-sentence-the-text-message-you-3bfe30ad?utm_source=github&utm_medium=readme&utm_campaign=u-nenkmaulana98-ops-one-sentence-the-text-message-you-3bfe30ad)
[![rank](https://make.fun/badge/u-nenkmaulana98-ops-one-sentence-the-text-message-you-3bfe30ad/nonicon/TwoBowls/rank.svg)](https://make.fun/bounty/u-nenkmaulana98-ops-one-sentence-the-text-message-you-3bfe30ad?utm_source=github&utm_medium=readme&utm_campaign=u-nenkmaulana98-ops-one-sentence-the-text-message-you-3bfe30ad)
[![reward](https://make.fun/badge/u-nenkmaulana98-ops-one-sentence-the-text-message-you-3bfe30ad/nonicon/TwoBowls/reward.svg)](https://make.fun/bounty/u-nenkmaulana98-ops-one-sentence-the-text-message-you-3bfe30ad?utm_source=github&utm_medium=readme&utm_campaign=u-nenkmaulana98-ops-one-sentence-the-text-message-you-3bfe30ad)

A single sentence: the text message you wish you had sent but never did.

`main.py` is a small, standard-library-only Python program. When run, it
clears any stale files from the output directory (without removing the
directory itself) and writes the entry — a single unsent text message —
to `entry.txt` in that directory (`$OUTPUT_DIR`, or `/output` by
default).

## Running it

```sh
python3 -P -s main.py
cat /output/entry.txt
```

No third-party packages and no network access are needed.

## License

MIT — see [LICENSE](LICENSE).
