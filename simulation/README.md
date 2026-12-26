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

## 0. Ear pendant on hook, no skin contact (corrected 2026-12-26)

Form factor per Cagatay: an **ear pendant** holding the electronics,
**hanging on a hook at the ear piercing — it does NOT touch the
skin.** A plug-in cable leads the electrodes to the ear (electrode
contact is a separate question, not designed here). This supersedes
the skin-sink boundary of commits f98685a/f44c786: the former main
path (0.155 W into skin at 0.25 W) no longer exists.

**Exact layer order outside -> inside:**

> **waterproof housing | heat-generating components | PCB |
> non-heat components | Kapton | battery | waterproof housing**

Both housing faces reject heat to ambient by natural convection +
radiation (h_eff 12 W/(m²K) assumed, exposed area x2.5 per face
assumed, face 2 cm², ambient 25 °C, power split 80/20, Kapton
50 µm/layer k=0.12, plastic housing 1 mm k=0.20). Hook/cable is
only a small conceptual thermal bridge (1000 K/W assumed to a 33 °C
ear sink; sensitivity 100–10000 K/W). All labelled assumptions, no
measured values. Compact, no block at the ear, is the design goal —
which caps face area and therefore convection.

Steady-state findings (model, assumptions above):

- 0.05 W / 3 Kapton: outer 29.7 °C, heat 30.4 °C, battery 29.8 °C,
  inner 29.3 °C. Compact carries easily at this budget.
- 0.1 W: outer 33.8 °C, heat 35.1 °C, battery 34.0 °C, inner
  32.9 °C. Still benign in the model.
- **0.25 W: outer 46.3 °C, heat 49.5 °C, PCB 48.6 °C, battery
  46.6 °C, inner 43.6 °C; split 0.128 W outer face / 0.111 W inner
  face / 0.011 W hook-cable.** Without the skin sink the pendant is
  much hotter than the superseded model (battery 39.2 -> 46.6 °C).
  No prolonged-contact risk from the pendant itself (it hangs
  free), but touch/snagging and battery temperature become the
  questions.
- 0.5 W: outer 67.2 °C, heat 73.5 °C, battery 67.6 °C, inner
  61.4 °C — beyond the ~60 °C Li-ion discharge reference of many
  datasheets. Compact does not carry at 0.5 W in this model.
- Sensitivities at 0.25 W: face 1 -> 4 cm² cools battery
  65.5 -> 36.2 °C (area is the lever, but compactness caps it);
  h_eff 6 -> 20 cools battery 63.6 -> 39.1 °C (still air vs.
  movement — do not design on the optimistic end); exposed area
  x10 (spreader concept) battery 36.6 °C; titanium-like housing
  0.5 mm battery 43.5 °C vs. plastic 2 mm 49.7 °C; Kapton 1 -> 10
  layers at 0.5 W cools battery only 68.0 -> 66.1 °C. Hook/cable
  bridge is negligible unless implausibly conductive (100 K/W
  would carry 0.058 W and cool battery to 42.3 °C — a metal hook
  is not a designed heat path and must not become one by accident
  toward the ear).

Design consequence (concept, not instruction): hook-hung removes
the skin-contact problem and the skin heat sink in one move.
Compact carries thermally only at a small power budget
(~0.05–0.1 W benign in model, 0.25 W hot, 0.5 W too hot); area,
spreading and housing conduction are the levers, Kapton count is
not. Reference values only — experts qualify real limits.

### Realistic operating range (fine sweep, 2026-12-26)

Design principle (Cagatay): stimulation power is very small and
capped; full device power is never used. Total dissipation is
therefore dominated by electronics overhead, not by the capped
stimulation share (not modelled separately). Above the prescribed
operating range the device is outside its measure and **may die**
(sacrificial element opens) — fail-safe, not fail-operational;
see [../docs/safety-and-risks.md](../docs/safety-and-risks.md)
section 5.3. Fine sweep 0.01–0.15 W total dissipation, same
assumptions as above; margins to reference values only (~43 °C
touch/snag reference, ~60 °C Li-ion discharge reference — not
approval):

| P [W] | zone | outer | heat | battery | inner | margin touch | margin battery |
|---|---|---|---|---|---|---|---|
| 0.01 | operating | 26.3 | 26.5 | 26.5 | 26.4 | 16.6 K | 33.5 K |
| 0.02 | operating | 27.2 | 27.5 | 27.3 | 27.2 | 15.8 K | 32.7 K |
| 0.03 | operating | 28.0 | 28.4 | 28.2 | 27.9 | 15.0 K | 31.8 K |
| 0.04 | operating | 28.8 | 29.4 | 29.0 | 28.6 | 14.2 K | 31.0 K |
| 0.05 | operating | 29.7 | 30.4 | 29.8 | 29.3 | 13.3 K | 30.2 K |
| 0.06 | operating | 30.5 | 31.3 | 30.7 | 30.0 | 12.5 K | 29.3 K |
| 0.07 | operating | 31.3 | 32.3 | 31.5 | 30.7 | 11.7 K | 28.5 K |
| 0.08 | operating | 32.2 | 33.2 | 32.4 | 31.4 | 10.8 K | 27.6 K |
| 0.09 | operating | 33.0 | 34.2 | 33.2 | 32.2 | 10.0 K | 26.8 K |
| 0.10 | operating | 33.8 | 35.1 | 34.0 | 32.9 | 9.2 K | 26.0 K |
| 0.11 | edge | 34.7 | 36.1 | 34.9 | 33.6 | 8.3 K | 25.1 K |
| 0.12 | edge | 35.5 | 37.1 | 35.7 | 34.3 | 7.5 K | 24.3 K |
| 0.13 | edge | 36.3 | 38.0 | 36.6 | 35.0 | 6.7 K | 23.4 K |
| 0.14 | edge | 37.2 | 39.0 | 37.4 | 35.7 | 5.8 K | 22.6 K |
| 0.15 | edge | 38.0 | 39.9 | 38.2 | 36.4 | 5.0 K | 21.8 K |

**Defined operating range (design condition, model): continuous
total dissipation ≤ 0.10 W** — at the limit outer 33.8 °C, battery
34.0 °C, margins 9.2 K (touch reference) and 26.0 K (battery
reference). 0.10–0.15 W is the edge (margins erode but stay
positive in the model); above 0.15 W is outside the prescribed
measure — fail-safe territory, not a design target. At 0.25 W
the touch reference is already exceeded (outer 46.3 °C).

Duty cycle (mean power, idle neglected, short cycle vs. thermal
time constant assumed; long bursts approach continuous-peak
temperatures): peak 0.25 W at 25 % duty = 0.0625 W mean → battery
30.9 °C instead of 46.6 °C continuous; peak 0.1 W at 50 % duty =
0.05 W mean → battery 29.8 °C. Intermittent operation is a strong
thermal lever, provided burst length stays short.

Overhead scenarios (assumed totals, not measurements): pendant
minimum with smartwatch offload 0.02 W → battery 27.3 °C; with
margin 0.05 W → 29.8 °C; pessimistic 0.08 W → 32.4 °C — all
inside the operating range. Everything local, optimistic 0.15 W
→ 38.2 °C (edge); everything local 0.25 W → 46.6 °C (outside).
Offloading sensing/control/radio to the smartwatch is what keeps
the pendant minimum inside the prescribed measure.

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

### Defense in depth (architecture quantification, 2026-12-26)

Layered protection concept per
[../docs/safety-architecture.md](../docs/safety-architecture.md):
two sacrificial/trenn elements in series with common-cause factor
β, watchdog timeout, independent current+duration limit as an
energy cap, self-test at start, temperature shutdown with latch.
All failure rates/thresholds are **labelled assumptions**; per-unit
fault energy only; ">10 pu·s" is an architecture-comparison proxy,
not a harm threshold.

| architecture (assumptions) | sacrificial layer failed | median | p99 | p99.9 | >10 pu·s |
|---|---|---|---|---|---|
| single element, p=2% | 2.06% | 0.5 | 600 | 1200 | 2.06% |
| two in series, independent | 0.06% | 0.5 | 1.6 | 2.7 | 0.06% |
| two in series, β=0.1 | 0.30% | 0.5 | 1.7 | 600 | 0.30% |
| two β=0.1 + watchdog 5 s (assumed) | 0.30% | 0.5 | 1.7 | 50 | 0.24% |
| **full: two β=0.1 + watchdog + independent cap 2 pu·s (assumed)** | 0.30% | 0.5 | 1.7 | **2.0** | **0%** |
| single, pessimistic p=10% | 10.06% | 0.53 | 1200 | 1200 | 10.06% |
| **full, pessimistic p=10%** | 1.92% | 0.51 | 2.0 | **2.0** | **0%** |

Reading: redundancy cuts frequency, common cause (β) eats much of
the gain, and only the **independent** limit bounds severity of
every single fault — frequency and severity are addressed by
different layers. Self-test (assumed latent-defect prevalence 1%
of starts): coverage 0/90/99% → undetected defect starts
1.0/0.10/0.01%, refused starts up to ~1.1%.

Temperature shutdown (pendant transient 60 min, assumed node
capacitances, assumed trip outer 40 °C / battery 45 °C, latched
to idle, thresholds **not qualified**): 0.25 W without shutdown
peaks outer/battery 45.5/45.6 °C, with trip at ~20.2 min peaks
40.0/38.8 °C; 0.5 W without 65.6/65.6 °C, with trip at ~5.3 min
peaks 40.0/34.6 °C.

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

Curriculum warm-up: [WARMUP.md](WARMUP.md). Tests: 22, all green
(analytic ΔT, transient→steady convergence, energy balance,
insulation ordering, redundancy, control stability, pendant energy
balance, Kapton weakness, no-skin-sink both-faces split, area scaling, exact
layer-order temperature ordering, housing thickness trapping heat,
operating-range sweep/margins, duty-cycle mean power, overhead
offload ordering).
