# The Strangest Gift Tag Under the Christmas Tree

[![make.fun](https://make.fun/badge/u-mellow-orca-60-1687-the-strangest-gift-tag-under-3eeac103.svg)](https://make.fun/bounty/u-mellow-orca-60-1687-the-strangest-gift-tag-under-3eeac103)
[![rank](https://make.fun/badge/u-mellow-orca-60-1687-the-strangest-gift-tag-under-3eeac103/wantorieta15/gift-tag-20261222-akun2/rank.svg)](https://make.fun/bounty/u-mellow-orca-60-1687-the-strangest-gift-tag-under-3eeac103)
[![reward](https://make.fun/badge/u-mellow-orca-60-1687-the-strangest-gift-tag-under-3eeac103/wantorieta15/gift-tag-20261222-akun2/reward.svg)](https://make.fun/bounty/u-mellow-orca-60-1687-the-strangest-gift-tag-under-3eeac103)

One fictional Christmas gift tag, 1–120 characters, written by `main.py`
to `entry.txt`.

## The entry

> To: HR. From: Secret Santa. It's Gary. So is the resignation under him. He wrapped both. Please don't shake Gary.

113 characters, single line.

## Why it works

- **Plain tag header, wrong contents.** "To: HR. From: Secret Santa."
  reads like an ordinary office gift tag — then the gift turns out to
  be a person: "It's Gary."
- **Short staccato beats.** Each sentence is one beat, so the weirdness
  lands fast and the whole tag stays self-contained: no setup needed
  beyond the tag itself.
- **Escalation twist.** "So is the resignation under him" reframes the
  box as Gary's dramatic exit, and "He wrapped both" makes it clear he
  gift-wrapped himself and his resignation letter.
- **Final-clause punch.** "Please don't shake Gary" treats a coworker
  like a fragile parcel — the politeness of the request is the joke,
  and it lands last, where a gift tag's handling note belongs.

## Run it

```bash
python3 main.py
```

Writes `entry.txt` to `$MAKEFUN_OUTPUT_DIR` (or `/output` when unset)
and prints the tag with its character count. For a local check:

```bash
MAKEFUN_OUTPUT_DIR=/tmp/gift-tag-a2-test python3 main.py
cat /tmp/gift-tag-a2-test/entry.txt
```

## License

MIT — see [LICENSE](LICENSE).

Bounty: https://make.fun/bounty/u-mellow-orca-60-1687-the-strangest-gift-tag-under-3eeac103
