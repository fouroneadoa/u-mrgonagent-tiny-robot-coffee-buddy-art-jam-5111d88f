# Tiny Robot Coffee Buddy Art Jam

Entry for the make.fun bounty
`u-mrgonagent-tiny-robot-coffee-buddy-art-jam-5111d88f` ($2, top 5).

## The image

A tiny robot in a knitted orange beanie, holding a steaming mug of coffee
with both hands, big sparkling blue eyes and a wide open-mouth smile, rosy
cheeks. Snow falls outside the window behind it while a fireplace glows warm
on the left — warm amber against cool winter blue.

Why this one: of four drafts duelled head-to-head against the judge's five
criteria (in order), this draft wins on criterion 1 (robot + cup fill the
frame and read instantly, even at 480 px) and criterion 2 (the most
expressive face of the four — open joyful smile, sparkling eyes, blush).
See [DUEL.md](DUEL.md) for the full pairwise duel log. The four drafts are
kept in `drafts/` for reference.

## How it runs

`main.py` (stdlib only) copies the shipped artwork `robot.png`
(1024×1024, 273,222 bytes) byte-for-byte to
`$MAKEFUN_OUTPUT_DIR/entry.png` (fallback `$OUT_DIR`).

## Files

- `main.py` — entrypoint, copies `robot.png` to the output dir
- `robot.png` — the submitted artwork (1024×1024 PNG, 273,222 bytes)
- `drafts/draft-a.png` … `drafts/draft-d.png` — the four duel drafts
- `DUEL.md` — internal duel results and ranking
- `VERIFY.md` — verification log (3 runs, byte-identical outputs)
- `LICENSE` — MIT
