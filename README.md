# IIT PokerBots 2026

**Runner-up (2nd Place), IIT PokerBots 2026**

Competing against 400+ teams from top IITs, I ranked 2nd in the prelims, 1st in the final hackathon, and 2nd overall.

**[View the DominatorBot presentation](docs/DominatorBot_Prelims_Strategy_Presentation.pptx)** for a detailed walkthrough of how I built and iteratively improved my preliminary-round bot, including its architecture, equity engine, auction optimization, opponent modelling, betting strategies, tournament-based evaluation, and performance analysis.

This repository contains the bots, experiments, and evaluation tooling I used to finish second at IIT PokerBots 2026. The competition used two different poker variants: Sneak Peek Hold'em during the seven-day preliminary round and Anaconda Hold'em in the finals. The finals were conducted as a four-hour, offline hackathon.

The competition organizers supplied the game engines, protocol packages, and problem statements. I developed the submitted bot strategies, experimental bots, tournament workflows, and analysis tooling collected here.

## Competition Stages

| Stage   | Variant            | Submitted bot                                            | Main idea                                                                                         |
| ------- | ------------------ | -------------------------------------------------------- | ------------------------------------------------------------------------------------------------- |
| Prelims | Sneak Peek Hold'em | [`prelims/bots/final_bot.py`](prelims/bots/final_bot.py) | Equity estimation, auction pricing, opponent adaptation, and position-aware betting               |
| Finals  | Anaconda Hold'em   | [`finals/bots/final_bot.py`](finals/bots/final_bot.py)   | Card-exchange optimization, card tracking, exact equity when possible, and selective trap betting |

## Strategy and Evaluation

The prelim bot uses an O(1) lookup table covering all 1,326 unique starting-hand combinations, followed by adaptive, street-aware Monte Carlo evaluation. When an opponent card is known on the river, it exhaustively enumerates the remaining possibilities for exact equity. Its simulation budget scales with the street and remaining time bank to stay within the competition's strict runtime limit.

The strategy has separate modes for information advantage and disadvantage. After winning the auction, it uses reliable equity for thin value bets and tighter call margins; after losing, it suppresses bluffs, applies greater skepticism to opponent bets, and limits investment without a monster hand. An opponent model recalibrated every 18 hands blends recent and cumulative behavior to adapt its calling, bluffing, and bet sizing.

The finals bot treats each forced card exchange as an optimization problem. It scores retained hand strength, avoids passing cards that improve known opponent holdings, tracks cards seen during exchanges, and switches to exact enumeration when the remaining hidden-card space is small enough.

Both stages include tournament harnesses for repeated head-to-head matches. These were used to compare strategies, expose high-variance behavior, and tune decision thresholds before submission. Earlier finals strategies are retained under [`finals/bots/experiments/`](finals/bots/experiments/) to show that iteration process.

### Tournament-Based Bot Selection

I developed around 120 bot variants based on different strategic ideas, then used `tournament.py` to test them against one another in actual head-to-head games. After each tournament, I studied the leaderboard and matchup results, combined the strongest ideas, and selected for performance, low variance, and limited overfitting. Instead of trusting a single noisy match, the harness runs configurable best-of series and ranks bots by match wins and aggregate bankroll, reducing the effect of poker variance on bot selection. It supports round-robin evaluation, parallel worker processes, draw replays, and a head-to-head leaderboard.

To make large experiments practical, the harness preloads the game engine once per worker and stores match results in a persistent cache. Fully cached matches are resolved immediately, workers receive only the cache entries they need, and atomic periodic writes preserve completed work across repeated runs or interruptions. This made it much faster to compare new strategy variants without rerunning unchanged matchups.

### Prelims Auction Optimization

For the Sneak Peek Hold'em auction, I used a data-driven workflow to determine how much the bot should bid for information. The [`analyze_auction.py`](prelims/analyze_auction.py) tool parses self-play logs, estimates hand equity and the value of seeing an opponent card with Monte Carlo simulation, and uses robust linear regression to predict the eventual pot size. It filters outliers and uses K-means to cluster hands into natural equity tiers. For each tier, it estimates the offensive value of seeing an opponent card and the defensive value of denying that information, then blends this theoretical value with observed opponent bid distributions to produce randomized bid ranges.

I then backtested the generated tiered policy against recorded auctions before putting its parameters into the submitted prelim bot. The final policy scales its bid with expected pot size and current equity, allowing it to pay more when the information is likely to be valuable while avoiding overpaying in weaker spots.

## Repository Layout

```text
.
├── prelims/                     # Sneak Peek Hold'em (seven-day preliminary round)
│   ├── bots/
│   │   ├── final_bot.py         # Submitted prelims bot (DominatorBot)
│   │   └── pkbot/               # Bot protocol (organizers)
│   ├── engine.py                # Match engine (organizers)
│   ├── config.py                # Bots and log folder used by the engine
│   ├── tournament.py            # Parallel round-robin harness
│   └── analyze_auction.py       # Auction-log analysis and bid tuning
├── finals/                      # Anaconda Hold'em (four-hour offline hackathon)
│   ├── bots/
│   │   ├── final_bot.py         # Submitted finals bot
│   │   ├── experiments/         # Earlier strategy variants
│   │   └── pkbot/               # Bot protocol (organizers)
│   ├── engine.py                # Match engine (organizers)
│   ├── config.py                # Bots and log folder used by the engine
│   └── tournament.py            # Parallel round-robin harness
├── docs/
│   ├── DominatorBot_Prelims_Strategy_Presentation.pptx
│   ├── prelims-problem-statement.pdf
│   ├── finals-problem-statement.pdf
│   └── prelims-bot-guide.md     # Prelims bot API guide (organizers)
└── requirements.txt
```

Both stages share the same shape: bots live in `bots/`, and `engine.py`, `config.py` and `tournament.py` sit next to them.

## Setup

Python 3.10–3.12 is recommended, because `eval7`, the hand evaluator both engines use, publishes prebuilt packages only for those versions.

```bash
python3 -m venv .venv
source .venv/bin/activate
python3 -m pip install -r requirements.txt
```

On Python 3.13 or newer, `eval7` is compiled from source. That needs a C compiler and Cython installed first:

```bash
python3 -m pip install cython setuptools wheel
python3 -m pip install --no-build-isolation -r requirements.txt
```

## Run the Bots

All commands work from the repository root, or from inside a stage folder with the `prelims/` or `finals/` prefix dropped.

```bash
python3 prelims/engine.py
python3 finals/engine.py
```

By default each engine plays the submitted bot against itself. Edit that stage's `config.py` to choose another matchup. Game logs (`.glog`) and bot output (`.plog`) are written to the stage's `logs/` folder.

## Run Tournaments

```bash
python3 prelims/tournament.py --workers 1 --best-of 1 --no-cache
python3 finals/tournament.py --workers 1 --best-of 1 --no-cache
```

Increase `--workers` and `--best-of` for broader comparisons. Results are cached in each stage's `tournament_cache.json`, so reruns only play new matchups. `--no-cache` bypasses the cache and `--clear-cache` deletes it. Caches and logs stay out of Git.

The bots in a tournament come from the `BOTS` list at the top of each `tournament.py`. The finals harness can also read them from a JSON file, with paths relative to `finals/bots/`:

```json
{"bots": [
  {"name": "Final", "file": "final_bot.py"},
  {"name": "Meta",  "file": "experiments/bot_meta.py"}
]}
```

```bash
python3 finals/tournament.py --workers 4 --best-of 3 --bots-json my_bots.json
```

## Analyze Prelim Auctions

```bash
python3 prelims/analyze_auction.py prelims/logs --bot FinalA
```

The analyzer reads every `.glog` in the folder and prints the expected-pot regression, equity tiers, recommended bid ranges and a backtest. Use logs from many matches: a single self-play game is too few hands to produce tiers.

## Documentation

* [Prelims bot strategy presentation](docs/DominatorBot_Prelims_Strategy_Presentation.pptx)
* [Prelims problem statement](docs/prelims-problem-statement.pdf)
* [Finals problem statement](docs/finals-problem-statement.pdf)
* [Prelims bot API guide](docs/prelims-bot-guide.md)
* Stage notes: [prelims](prelims/README.md) · [finals](finals/README.md)

## Attribution

Competition engines, `pkbot` protocol code, the bot API guide, and problem statements belong to their respective IIT PokerBots 2026 organizers. Bot strategies and evaluation tooling in this repository are by Anant Jain.
