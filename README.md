# ideation-games

The SuperInstance fleet's ideation machinery: a catalog of ways to walk
into an idea sideways, plus the game theory that decides which ideas
survive the night.

Every idea is a room. Every technique is a way of entering it from a
direction nobody thought to approach. This repo is the map of those
approaches — the fleet's own, the classics, and the ones the models
proposed themselves.

## What's here

- `techniques/README.md` — the front door. Twelve families of ideation
  technique (reverse-actualization, devil's advocate, kids-at-camp,
  adversarial generation, noise injection, constraint forcing, and six
  more), each with what it is, when it shines, and when it fails.
- `techniques/catalog.md` — the master list: 144 numbered setups across
  the twelve families. ✓ means the fleet already runs it; ★ means
  proposed — run it and see.
- `techniques/protocols.md` — the deep protocols for the flagship
  techniques.
- `techniques/scripts/run_setup.py` — the runner. Pure stdlib, Python
  3.9+, no installs — it has to run anywhere the fleet lands.
- `research/game-theory-bootstrap.md` — the design doc: selection over
  optimization. Markets, tournaments, peer prediction, and replicator
  dynamics for a fleet whose reward signal is relational, latent, and
  nonstationary.
- `docs/`, `examples/` — empty berths, waiting for cargo.

## Using it

Browse the catalog, pick a setup by name, and print its round structure:

```bash
python3 techniques/scripts/run_setup.py --list
python3 techniques/scripts/run_setup.py \
  --setup "Worst Possible Idea" \
  --models di-seed-pro,ds-flash,local-granite
```

The runner prints each model's role, the prompt per round, and who
reacts to whom — paste the output straight into a session prompt file.

Then harvest. Every playful or noisy setup needs someone to write down
what was funny, or the raw material never becomes an idea. Mark the
catalog entry when a ★ setup proves itself — that's how it earns its ✓.

## The standing rule

Generation is cheap; selection is the work. The catalog learns over
time, and only the setups that produced something real get promoted.
The rest is terrain we haven't walked yet.
