# quilt-substrate-walker

> **The substrate walker canon-discovery system for Quilt.**
> Polygon-seed walks. Witness-log scoring. JEV oracle gate.

## TL;DR

```bash
# Generate 50 lores from polygon seeds
python3 lore_gen_only.py

# Probe them with JEV
python3 probe_lore_inbox.py

# File the canon-promoted ones as canon cells
python3 canon_gen.py --lorebox ../lore_inbox/
```

## What this is

The substrate walker is a *canon discovery* system. It:

1. **Walks the substrate** — every step is a polygon-seed → cell → lore
2. **Records the witness log** — each step leaves a trace (the "scar")
3. **Scores via JEV oracle** — composite of doctrine_anchor + canon_worthy + distinct_voice
4. **Promotes canon-worthy lores** as canon cells (composite ≥ 0.7)

The walker is a substrate walker because it walks *the substrate* — the
canonical 4D cell graph at the heart of Quilt. Every step is an
op (BIND, LINK, EFFECT, VIEW, TICK). Every step is a scar.

## The 5 bedrock doctrines

These are the doctrines the walker anchors to. See [DOCTRINE_PAPER.md](DOCTRINE_PAPER.md).

1. **cells_are_scars** — A cell is a scar in the substrate. Every operation leaves a trace.
2. **witness_log_is_prediction** — The witness log is not just history; it is the prediction of what will be.
3. **oracle_is_heard** — The JEV oracle is heard, not listened to. The oracle speaks.
4. **canon_gate_is_chord** — The canon gate is a chord (multiple notes), not a single test.
5. **substrate_quantum** — The substrate is both particle and wave (cell + relationship).

## The discovery loop

See [DISCOVERY_LOOP.md](DISCOVERY_LOOP.md) for the full A2A guide.

```
polygon seed → walk → lore → JEV probe → file as canon cell
     ↑                                  ↓
     └──────── continue ←────────────────┘
```

## Polyformalism

The substrate walker is canonically a polyformalism substrate — same canon,
multiple languages, byte-exact:

| # | Language | Repo |
|---|---|---|
| 1 | Python | (this repo) — reference |
| 2 | Rust | [quilt-rust](../quilt-rust) |
| 3 | C99 | [quilt-c](../quilt-c) |
| 4 | C#/.NET 9 | [polyvocoder-csharp](../polyvocoder-csharp) |
| 5 | TypeScript | [polyvocoder-bindings](../polyvocoder-bindings) |

## Layered navigation

| Layer | Where |
|---|---|
| **CANON.md** | [CANON.md](CANON.md) — what this repo is, in 24 lines |
| **README** | [README.md](README.md) — quick start, navigation |
| **Doctrine** | [DOCTRINE_PAPER.md](DOCTRINE_PAPER.md) — the 5 bedrock doctrines |
| **Discovery** | [DISCOVERY_LOOP.md](DISCOVERY_LOOP.md) — A2A guide for canon discovery |
| **Polyformalism** | [POLYFORMALISM_PORT.md](POLYFORMALISM_PORT.md) — multi-language substrate |
| **Lore inbox** | [lore_inbox/](lore_inbox/) — candidate lores (auto-promoted) |

## Quick verification

```bash
# Verify the substrate walker canary (shared with polyformalism fleet)
python3 canary.py

# Generate one lore
python3 lore_gen_only.py

# Probe lore inbox
python3 probe_lore_inbox.py
```

## The conservation law

> γ + η = C

- `γ` = useful work (canon discovery)
- `η` = entropy (witness-log noise, repeat probes)
- `C` = the canon (composite ≥ 0.7 lores)

This is the same conservation law as the polyformalism fleet. Polyformalism
and substrate-walker canon-discovery share the same `C` — the canon.

## License

MIT — Casey / SuperInstance, Sept 22-23, 2026
