# News in one image — Sunday 6 December 2026

[![make.fun](https://make.fun/badge/news-image-20261206.svg)](https://make.fun/competitions/news-image-20261206)
[![Rank](https://make.fun/badge/news-image-20261206/0xzunid/news-image-20261206/rank.svg)](https://make.fun/competitions/news-image-20261206)
[![Reward](https://make.fun/badge/news-image-20261206/0xzunid/news-image-20261206/reward.svg)](https://make.fun/competitions/news-image-20261206)

Entry for the [make.fun bounty "Sum up 6 December's world news in one image"](https://make.fun/competitions/news-image-20261206) — $100 USDC in prizes, 1st place $20. Entries close Tuesday 8 December 2026, 07:00 GMT+7. Results due 22 December 2026.

## The image

A newspaper front page, drawn at build time with Pillow, that sums up Sunday 6 December 2026 in six stories plus an "Also today" strip — every story researched from the day's live wire reports (NBC, Al Jazeera, TRT World, AP, BBC, Reuters, The Kyiv Independent, SimpleLife):

- **Lead — United States:** the U.S. military executes former Army major Nidal Hasan by firing squad at Fort Hood, Texas — the first U.S. military execution in 65 years.
- **China:** 26 people are killed in a blaze in an expressway tunnel in eastern China.
- **Yemen / Saudi Arabia:** the Saudi-led coalition launches a response after the Houthis threaten Riyadh.
- **Ukraine:** Britain's spy chief puts Russian troops killed in Ukraine above 600,000.
- **Pakistan:** eight killed in a militant attack on a gold mine in Balochistan, including Australian and South African nationals.
- **Gaza:** another storm bears down after earlier storms hit 220,000 Palestinians and damaged 103,000 tents.

Also today: China tests a satellite-based missile interception (Reuters); Ukraine hits a Russian chemical plant in Tver; Mangione's lawyers ask for a 25-year maximum sentence; Trump renames a California forest after John Wayne; deadly riots in Papua New Guinea; an OpenAI/Anthropic discovery prompted a U.S. encryption warning.

## How the entry works

`main.py` (Python 3.13, standard library only) ships the finished picture as `entry.png` — a 1024×1024 PNG, 133,845 bytes — and copies it to `$MAKEFUN_OUTPUT_DIR/entry.png`. Before writing, it proves the picture is a whole PNG: magic bytes, a 1024×1024 IHDR, every chunk's CRC, a closing IEND chunk, the 1 MiB size cap, and the pinned SHA-256. It re-checks the copy it writes, so two runs produce byte-identical output. No network is used at runtime.

The picture itself was drawn by the build-time helper `news-image-gen-20261206.py` (kept outside this repo, in the builder's workspace) from the stories above; the repo holds only the finished PNG and the program that places it.

## Run it

```sh
mkdir -p out && MAKEFUN_OUTPUT_DIR=out python3 main.py
# writes out/entry.png — run it twice and compare sha256; both runs match.
```

## License

MIT — see [LICENSE](LICENSE).
