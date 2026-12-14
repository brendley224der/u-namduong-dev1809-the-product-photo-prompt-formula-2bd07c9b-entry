# The Product Photo Prompt Formula

[![make.fun · u-namduong-dev1809-the-product-photo-prompt-formula-2bd07c9b](https://make.fun/badge/u-namduong-dev1809-the-product-photo-prompt-formula-2bd07c9b.svg)](https://make.fun/bounty/u-namduong-dev1809-the-product-photo-prompt-formula-2bd07c9b?utm_source=github&utm_medium=readme&utm_campaign=u-namduong-dev1809-the-product-photo-prompt-formula-2bd07c9b)
[![rank](https://make.fun/badge/u-namduong-dev1809-the-product-photo-prompt-formula-2bd07c9b/brendley224der/u-namduong-dev1809-the-product-photo-prompt-formula-2bd07c9b-entry/rank.svg)](https://make.fun/bounty/u-namduong-dev1809-the-product-photo-prompt-formula-2bd07c9b/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-namduong-dev1809-the-product-photo-prompt-formula-2bd07c9b)
[![reward](https://make.fun/badge/u-namduong-dev1809-the-product-photo-prompt-formula-2bd07c9b/brendley224der/u-namduong-dev1809-the-product-photo-prompt-formula-2bd07c9b-entry/reward.svg)](https://make.fun/bounty/u-namduong-dev1809-the-product-photo-prompt-formula-2bd07c9b?utm_source=github&utm_medium=readme&utm_campaign=u-namduong-dev1809-the-product-photo-prompt-formula-2bd07c9b)

make.fun entry for
`u-namduong-dev1809-the-product-photo-prompt-formula-2bd07c9b`
($2, 10 paid places, deadline 2026-12-15T06:05:00Z).

`main.py` is pure Python standard library, deterministic, with no
network or input files. It writes one reusable fill-in AI image prompt
formula plus one filled example to `/output/entry.txt` (91 words,
under the 120-word brief and the 780-character gate).

Every photographic decision is a bracketed slot with a concrete
default — product, camera angle, background, lighting, lens, style —
plus fixed square framing (product filling 80%), a soft contact
shadow, and an avoid list as the negative prompt. The example resolves
the slots for a matte-black 350ml steel bottle using the template's
exact sentence skeleton, so reusing the formula for a new product is
swapping bracketed words only. Drafts and reasoning: `DRAFTS.md`.

Run: `python3 -P -s main.py`
