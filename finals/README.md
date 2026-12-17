# Finals: Anaconda Hold'em

This directory contains the organizer-supplied finals engine and my submitted
bot for IIT PokerBots 2026.

Anaconda Hold'em deals seven private cards to each player and requires exchanges
of three, two, and one card before successive betting rounds. The submitted bot
optimizes those exchanges, tracks cards it has seen, estimates the opponent's
known holdings, and uses exact equity when the hidden state is sufficiently
constrained.

## Contents

- `bots/final_bot.py`: submitted finals bot
- `bots/experiments/`: earlier strategy variants (below)
- `bots/pkbot/`: organizer-provided bot protocol
- `engine.py`: organizer-provided match engine
- `config.py`: the two bots and the log folder the engine uses
- `tournament.py`: parallel round-robin evaluation harness

## Experiments

Strategies built and compared during the four-hour hackathon before settling on
`final_bot.py`:

| Bot | Idea |
| --- | --- |
| [`bot_equity.py`](bots/experiments/bot_equity.py) | Normalized eval7 hand strength drives every decision |
| [`bot_opponent.py`](bots/experiments/bot_opponent.py) | Adapts betting thresholds to opponent behavior |
| [`bot_blocker.py`](bots/experiments/bot_blocker.py) | Uses blockers to choose passes and bluff spots |
| [`bot_pass_trap.py`](bots/experiments/bot_pass_trap.py) | Retained-card synergy plus check-raise traps |
| [`bot_hybrid.py`](bots/experiments/bot_hybrid.py) | Weighted blend of equity, opponent, and blocker signals |
| [`bot_meta.py`](bots/experiments/bot_meta.py) | Adaptive mix of equity, blockers, SPR, and opponent data |

## Run

Install dependencies first (see [Setup](../README.md#setup)). From the
repository root:

```bash
python3 finals/engine.py
python3 finals/tournament.py --workers 1 --best-of 1 --no-cache
```

`config.py` defaults to self-play between two instances of `bots/final_bot.py`.
Bot paths in `config.py` and in a tournament `--bots-json` file are relative to
`bots/`, for example `experiments/bot_meta.py`.

Game logs and bot output are written to `logs/`.

See the [finals problem statement](../docs/finals-problem-statement.pdf) for the
full competition format.
