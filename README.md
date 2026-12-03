# The World in One Day — Thursday, 3 December 2026

A one-image summary of the world's news of Thursday, 3 December 2026,
built for the make.fun **news-image-20261203** bounty.

![competition](https://make.fun/badge/news-image-20261203.svg)
![rank](https://make.fun/badge/news-image-20261203/Aldrinxjarot/news-image-20261203/rank.svg)
![reward](https://make.fun/badge/news-image-20261203/Aldrinxjarot/news-image-20261203/reward.svg)

[Bounty page](https://make.fun/bounty/news-image-20261203)

## The picture

- **Hero — Kyiv, Ukraine:** Russia's all-day Shahed drone wave kills at
  least 21 people across Ukraine and damages Germany's embassy and the
  National Opera in Kyiv; six more die at a Kharkiv bus station
  (Reuters).
- **Riyadh, Saudi Arabia:** debris from an intercepted Houthi cruise
  missile hits an office tower in the Olaya district, injuring four
  (Reuters).
- **Beijing, China:** Kim Jong Un wraps up the first state visit to
  China by a North Korean leader since 1982, calling Beijing his
  "first strategic task" as Xi Jinping pledges unwavering support
  (AP / KCNA).
- **Papua, Indonesia:** the death toll from riots across Papua rises to
  10 and President Prabowo Subianto orders an investigation (Reuters).
- **Washington, United States:** Nvidia CEO Jensen Huang faces his
  first public Senate hearing over AI-chip smuggling to China, as the
  Justice Department subpoenas Nvidia (The Times / Fox Business).

## How it runs

`main.py` (Python 3.13, standard library only) copies the committed
`entry.png` into `$MAKEFUN_OUTPUT_DIR`. The image itself is drawn by
`make_image.py` (Pillow, build time only) and committed as
`entry.png`, so the graded program is deterministic: two runs write
byte-identical output.
