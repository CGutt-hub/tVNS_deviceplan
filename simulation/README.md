# vagalBrake simulation (concept model)

**Model, not measurement. No medical approval. No stimulation-circuit
design and no stimulation parameters.** This program tests three
concept questions *before* physiological efficacy is even a topic,
per [../docs/safety-and-risks.md](../docs/safety-and-risks.md).

Run (Python 3.11+, stdlib only):

```bash
python3 vagalbrake_sim.py          # human-readable report
python3 vagalbrake_sim.py --json   # machine-readable
python3 -c "import tests.test_sim as t; [f() for k,f in vars(t).items() if k.startswith('test_')]"
```

## 1. Thermal sandwich (RC network)

Nodes: hot side → interlayer → insulation → skin side (sink 33 °C,
assumed), battery branch via its own insulation to ambient (25 °C).
Contact area 4 cm², all material values are **labelled assumptions**
(typical literature magnitudes: Kapton k≈0.12, aerogel k≈0.020,
silicone k≈0.20 W/(m·K)) — verify against datasheets before any use.

Key model findings (assumptions above, steady state):

- Skin-side temperature stays modest even at 0.5 W (Kapton 0.1 mm:
  36.5 °C; aerogel 2 mm: 35.3 °C) because the skin sink dominates.
- **The hot side is the problem, not the skin:** better insulation
  traps heat — aerogel 2 mm at 0.5 W puts the hot node at ~114 °C,
  at 1 W ~198 °C. Insulation without a heat-escape path (spreader,
  venting to ambient side, power budget) cooks the electronics and,
  via the battery branch, eventually the cell (47.8 °C at 1 W,
  aerogel 4 mm).
- Kapton alone (thin) keeps the hot side far cooler (48.9 °C at
  0.5 W) at slightly warmer skin. The sandwich needs a designed
  heat path *away from both* skin and battery, not maximal insulation.
- Reference values only (~43 °C prolonged skin contact, ~60 °C Li-ion
  discharge rating in many datasheets) — experts must qualify limits.

## 2. Protection fault behaviour (per-unit, ratios only)

Monte-Carlo over assumed fault multipliers and an assumed
fail-shorted probability for the sacrificial resistor. No real
voltages/currents. Findings: a single element leaves the assumed
fail-short fraction (2 % → 2.1 % of faults unprotected, p99 fault
energy ~600 pu·s vs. median 0.5); two in series (conceptual
redundancy) cut unprotected faults to ~0.1 %. The concept gap is
not the median case but the tail: fail-short mode, no normal-operation
current limit, no detection that the element already opened.

## 3. Control loop (abstract units, stability only)

Noradrenergic load as state variable, delayed/noisy pulse-proxy
sensor, proportional counter-regulation. Findings: moderate gain
with short delay is stable; high gain × long sensor delay (60–180 s,
plausible for HRV-derived proxies) oscillates and overshoots below
target — a dynamic "brake" can become a pendulum. Delay, not gain
alone, is the stability budget. No efficacy claim whatsoever.

## Open questions for the expert round

- Real hot-side power budget and heat-escape path; measured material
  data under compression/sweat; qualified skin/battery limits.
- Sacrificial element: proven fail-open behaviour, redundancy,
  open-detection, independent current limit, duration limit.
- Sensor proxy validity and delay; fail-safe state on sensor loss;
  oscillation guard (gain scheduling / rate limit) as concept.
- Everything in ../docs/safety-and-risks.md remains binding.

Curriculum warm-up: [WARMUP.md](WARMUP.md). Tests: 8, all green
(analytic ΔT, transient→steady convergence, energy balance,
insulation ordering, redundancy, control stability).
