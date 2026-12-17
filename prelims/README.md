# Prelims: Sneak Peek Hold'em

This directory contains the organizer-supplied preliminary-round engine and my
submitted bot for IIT PokerBots 2026.

The preliminary variant is Sneak Peek Hold'em. Its additional auction reveals
information about an opponent card, so the submitted strategy combines equity,
pot size, opponent bidding, and the value of information.

## Contents

- `bots/final_bot.py`: submitted preliminary bot (DominatorBot)
- `bots/pkbot/`: organizer-provided bot protocol
- `engine.py`: organizer-provided match engine
- `config.py`: the two bots and the log folder the engine uses
- `tournament.py`: parallel round-robin evaluation harness
- `analyze_auction.py`: auction-log analysis and bid-range tuning

## Run

Install dependencies first (see [Setup](../README.md#setup)). From the
repository root:

```bash
python3 prelims/engine.py
python3 prelims/tournament.py --workers 1 --best-of 1 --no-cache
python3 prelims/analyze_auction.py prelims/logs --bot FinalA
```

`config.py` defaults to self-play between two instances of `bots/final_bot.py`.
To test other bots, point `BOT_1_FILE` / `BOT_2_FILE` at them, or edit the
`BOTS` list at the top of `tournament.py`. New bots go in `bots/` so they can
import `pkbot`.

Game logs and bot output are written to `logs/`.

See the [bot API guide](../docs/prelims-bot-guide.md) and the
[prelims problem statement](../docs/prelims-problem-statement.pdf) for the
protocol and full rules.
