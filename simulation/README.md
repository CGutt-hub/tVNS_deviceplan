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

## 0. Ear-pendant form factor (added 2026-12-26)

Form factor per Cagatay: an **ear pendant** holding the electronics.
Outward-facing side = heat-generating / heat-rejecting; inward side =
not heat-generating, because the battery sits there; the PCB is
additionally **wrapped in Kapton on the battery-facing side**.

Model layer order outside -> inside: outer surface
(convection+radiation to ambient) -> outer shell -> PCB (power
injected) -> Kapton wrap (n layers) -> battery -> inner housing ->
inner surface (contact to skin sink 33 °C). Labelled assumptions:
face area 2 cm², ambient 25 °C, h_eff 12 W/(m²K) still air, exposed
area x2.5 face area, Kapton 50 µm/wrap at k=0.12 W/(m·K), skin
contact 15 K/W. No measured values.

Steady-state findings (model, assumptions above):

- At 0.25 W / 3 wraps: outer surface 39.5 °C, PCB 40.5 °C,
  **battery 39.5 °C**, inner surface 35.4 °C. Only 0.087 W of
  0.25 W leaves outside; **0.163 W flows inward to the skin sink**.
  Small-area natural convection is poor (convection resistance
  ~167 K/W), so the intended outward heat path is NOT the main path
  at pendant size — the ear/skin is.
- **Kapton wrap barely protects the battery in steady state:**
  1 -> 10 wraps at 0.5 W cools the battery only 47.7 -> 46.6 °C,
  while the PCB heats 48.5 -> 53.7 °C. Reason: the battery sits
  *in* the heat path to the skin sink; its temperature is set
  mostly by that path, not by the wrap. Kapton is an electrical
  insulator and heat-resistant, but thin wraps are a weak thermal
  resistance (3 wraps ~6.2 K/W at 2 cm²). The wrap helps
  transiently / against hotspots and electrically — it is not a
  thermal shield for the cell.
- Power is the dominant lever: 0.05 W stays near skin temperature
  everywhere (battery 33.2 °C); 0.5 W puts outer surface at
  48.0 °C (touch/burn reference question) and battery at 47.5 °C
  (3 wraps). Reference values only (~43 °C prolonged skin contact,
  ~60 °C Li-ion discharge in many datasheets) — experts qualify.
- Area helps more than wraps: face 1 -> 4 cm² at 0.25 W cools
  battery 45.2 -> 36.3 °C and outer 45.9 -> 35.9 °C. Exposed
  area x10 (spreader/fins concept) flips the split: 0.195 W out,
  0.055 W to skin, battery 35.2 °C.
- Poor/intermittent skin contact backfires thermally: contact
  R 15 -> 100 K/W at 0.25 W heats battery 39.5 -> 47.8 °C and
  inner surface to 44.9 °C. A pendant that hangs free instead of
  touching loses its main heat sink.

Design consequence (concept, not instruction): outward heat
rejection needs area/spreading, the power budget must be small,
and battery protection needs a heat path that bypasses the cell —
more Kapton wraps alone do not do it.

## 1. Thermal sandwich, earlier patch geometry (RC network, kept for comparison)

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

Curriculum warm-up: [WARMUP.md](WARMUP.md). Tests: 13, all green
(analytic ΔT, transient→steady convergence, energy balance,
insulation ordering, redundancy, control stability, pendant energy
balance, Kapton-wrap weakness, inward heat split, area scaling).
