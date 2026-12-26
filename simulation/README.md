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

## 0. Ear-pendant form factor, exact layer order (corrected 2026-12-26)

Form factor per Cagatay: an **ear pendant** holding the electronics.
**Exact layer order outside -> inside (Cagatay's correction,
superseding the earlier wrong order outer shell -> PCB -> Kapton
wrap -> battery -> inner housing):**

> **waterproof housing | heat-generating components | PCB |
> non-heat components | Kapton | battery | waterproof housing**
> (skin side)

Heat components sit directly at the outer waterproof housing (heat
rejection outward); the battery sits between Kapton and the inner
waterproof housing, close to skin. **Waterproof also means
thermally closed:** the housing (plastic assumed k=0.20 W/(m·K),
1 mm default = 25 K/W at 2 cm²; seal/IP is a concept, no rating
claimed) is a thermal resistance in both directions.
Labelled assumptions: face area 2 cm², ambient 25 °C, skin sink
33 °C, h_eff 12 W/(m²K) still air, exposed area x2.5, Kapton
50 µm/layer at k=0.12, skin contact 15 K/W, power split 80 % heat
components / 20 % non-heat components. No measured values.

Steady-state findings (model, assumptions above):

- At 0.25 W / 3 Kapton layers, plastic housing 1 mm: outer surface
  40.9 °C, heat components 43.3 °C, PCB 41.9 °C, non-heat 40.5 °C,
  Kapton 40.2 °C, **battery 39.2 °C**, inner surface 35.3 °C.
  Only 0.095 W leaves outside; **0.155 W flows to the skin sink**.
  The corrected order helps the battery a little vs. the old model
  (39.5 -> 39.2 °C) but does not flip the split: small-area natural
  convection (~167 K/W) is still the bottleneck, not the layer order.
- At 0.5 W / 3 layers: outer 51.8 °C, heat 55.8 °C, battery
  46.6 °C, inner 38.1 °C, split 0.161 W out / 0.339 W to skin.
  At 0.05 W everything stays near skin temperature (battery 33.3 °C).
- **Housing thickness/material is a real lever, Kapton count is not:**
  plastic 0.5 -> 2 mm at 0.25 W heats battery 37.3 -> 42.8 °C
  (waterproof = thermally closed, both directions). Titanium-like
  metal housing 0.5 mm (assumed k=7) cools battery to 35.5 °C and
  heat components to 39.8 °C — but a metal shell also spreads heat
  to the skin side (inner 35.4 °C, q_skin 0.161 W) and raises
  electrical-isolation/sealing questions. Kapton 1 -> 10 layers at
  0.5 W cools battery only 46.8 -> 45.9 °C while heat components
  rise 54.7 -> 59.1 °C.
- Area/spreading still dominates: face 1 -> 4 cm² at 0.25 W cools
  battery 44.4 -> 36.2 °C; exposed area x10 flips the split
  (0.179 W out, 0.071 W to skin, battery 35.8 °C).
- Poor skin contact backfires: contact R 15 -> 100 K/W heats
  battery 39.2 -> 47.7 °C, inner surface 44.7 °C.

Design consequence (concept, not instruction): the exact order is
thermally coherent (heat at the outer wall, battery last before the
inner wall), but it only carries at small power budget; outward
rejection needs area/spreading and a housing that conducts outward
without cooking the skin side. Reference values only (~43 °C
prolonged skin contact, ~60 °C Li-ion discharge in many datasheets)
— experts qualify real limits.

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

Curriculum warm-up: [WARMUP.md](WARMUP.md). Tests: 15, all green
(analytic ΔT, transient→steady convergence, energy balance,
insulation ordering, redundancy, control stability, pendant energy
balance, Kapton weakness, inward heat split, area scaling, exact
layer-order temperature ordering, housing thickness trapping heat).
