# news-image-20261125 — World News, Wednesday 25 November 2026

[![make.fun · news-image-20261125](https://make.fun/badge/news-image-20261125.svg)](https://make.fun/bounty/news-image-20261125?utm_source=github&utm_medium=readme&utm_campaign=news-image-20261125)
[![rank](https://make.fun/badge/news-image-20261125/Rizal556z/news-image-20261125/rank.svg)](https://make.fun/bounty/news-image-20261125/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=news-image-20261125)
[![reward](https://make.fun/badge/news-image-20261125/Rizal556z/news-image-20261125/reward.svg)](https://make.fun/bounty/news-image-20261125?utm_source=github&utm_medium=readme&utm_campaign=news-image-20261125)

Entry for the [make.fun bounty "Sum up 25 November's world news in one image"](https://make.fun/bounty/news-image-20261125) — $100 pot, top 50 share.

## The image (newspaper front page, following the 24 November v3)

A cream-paper newspaper front page in English for **Wednesday, 25
November 2026** — "THE WORLD IN ONE DAY · 16 STORIES · 7 REGIONS"
— in the same newspaper style as the 24 November entry. It has a
huge black serif date masthead, a red italic deck line, region chips
with counts (Europe 3, Middle East 4, Asia 3, Americas 2, Africa 1,
Oceania 1, World 2), and **12 numbered illustrated cards** in the
grid, each with a location kicker, a REPORTED / CLAIM / ONGOING
status tag, a bold headline, a detail line, and a source line:
Shenzhou-24 launching Pakistan's first astronaut to Tiangong; two
tankers hit by mines in the Strait of Hormuz; Putin vowing
"inevitable" retaliation for the refinery strikes; Norway pledging
$7bn to Ukraine in 2027; the EU proposing a 22nd Russia sanctions
package (60 banks off SWIFT); Huawei convicted in the US sanctions
case; the Australia–Solomon Islands security treaty; Nvidia sliding
7% as the AI rally fades; the Cartagena supermarket hostage
standoff; Senegal regaining the Africa Cup of Nations title; the
Houthi strike on Riyadh's KAFD tower wounding 11; and Spain heading
to a snap election on 29 November. A dark "THE DAY IN NUMBERS"
sidebar (7, 60, 2, 20, 259) and a "WHERE IT HAPPENED" dotted world
map with numbered pins sit beside the cards. Below them, an "ALSO
ON WEDNESDAY 25 NOVEMBER" list carries the three further verified
stories — the Democrats winning a House majority of at least 259
seats, Britain formally recognising the Rohingya genocide and
sanctioning five Myanmar generals, and the fire at an Indonesian
candy factory leaving 34 workers missing — alongside the Gaza
Al-Shati camp strike (four killed) as a thirteenth illustrated card.
A gold MARKETS strip keeps the verified Tuesday 24 November closes
(S&P 500 7,201 −0.5%, Nikkei −2.76%, Brent $87.49, Sensex +1.8%).
A red DATE CHECK footer explains what was left out and why, with a
HOW SURE legend (REPORTED = carried by the day's wires or
officials; CLAIM = one side's account, labelled as such).

The poster was generated in the build session, then corrected
in-session with PIL: card 4's REPORTED pill had overlapped
"Reuters", and card 12's source line wrongly read "civil defence"
for a Saudi-reported strike — both were fixed deterministically
and the result was read back at full size and verified legible and
correctly spelled in English.

Every headline was checked against more than one reputable source
(Xinhua / CMSA and Aviation Week on Shenzhou-24; Reuters via One
Turn and the Middle East Forum on Hormuz; the Kyiv Independent and
Reuters on Norway's $7bn; Reuters on the EU sanctions package and
Spain's election; the day's wires on the markets) before the poster
was drawn. Events from earlier days (COP31's collapse, the Merkury
sinking) are not shown as today's news.

## How it works

`main.py` (Python 3.13, pure standard library, no network) copies the
`entry.png` image held in this repository to `/output/entry.png`.
Both grading runs therefore write identical bytes. The output file
is written with `os.open` and chmodded to `0644` explicitly, so the
grader can read it under any umask.

```sh
mkdir -p out && MAKEFUN_OUTPUT_DIR=out python3 main.py
```

## License

MIT — see [LICENSE](LICENSE).
