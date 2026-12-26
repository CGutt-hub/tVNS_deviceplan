#!/usr/bin/env python3
"""vagalBrake concept simulation: ear-pendant thermal sandwich,
protection fault behaviour, and abstract control-loop stability.

MODEL, NOT MEASUREMENT. Every material value below is a labelled
assumption (typical literature order of magnitude), not a measured
property of any real build. Nothing here designs a stimulation circuit
or gives stimulation parameters; the protection model works in
normalised per-unit quantities and only quantifies fault behaviour of
the sacrificial-resistor concept. No output is a medical approval.

Stdlib only. Run:  python3 vagalbrake_sim.py [--json]
"""
from __future__ import annotations
import argparse, json, math, random
from dataclasses import dataclass, field

# ---------------------------------------------------------------- thermal
@dataclass
class Layer:
    name: str
    k: float          # W/(m*K)   ASSUMPTION, typical literature magnitude
    thickness_m: float
    rho: float        # kg/m^3    ASSUMPTION
    cp: float         # J/(kg*K)  ASSUMPTION
    def resistance(self, area_m2: float) -> float:   # K/W
        return self.thickness_m / (self.k * area_m2)
    def capacitance(self, area_m2: float) -> float:  # J/K
        return self.rho * self.cp * area_m2 * self.thickness_m

# Assumed material magnitudes (labelled assumptions, verify by datasheet):
KAPTON   = lambda d: Layer("Kapton/polyimide (assumed k=0.12)", 0.12, d, 1420, 1090)
AEROGEL  = lambda d: Layer("Aerogel mat (assumed k=0.020)",    0.020, d, 150, 1000)
SILICONE = lambda d: Layer("Silicone interlayer (assumed k=0.20)", 0.20, d, 1100, 1460)
PCB      = lambda d: Layer("FR4-ish hot side carrier (assumed k=0.30)", 0.30, d, 1850, 1000)

@dataclass
class ThermalConfig:
    area_m2: float = 4e-4            # 4 cm^2 contact patch, ASSUMPTION
    power_w: float = 0.25            # hot-side dissipation, swept
    skin_sink_c: float = 33.0        # skin surface boundary, ASSUMPTION
    ambient_c: float = 25.0
    contact_r: float = 8.0           # K/W skin contact, ASSUMPTION
    battery_r_to_ambient: float = 40.0  # K/W, ASSUMPTION (small cell, still air)
    insulation: Layer = field(default_factory=lambda: AEROGEL(0.002))
    interlayer: Layer = field(default_factory=lambda: SILICONE(0.001))
    carrier: Layer = field(default_factory=lambda: PCB(0.0016))
    battery_insulation: Layer = field(default_factory=lambda: AEROGEL(0.003))

def thermal_network(cfg: ThermalConfig):
    """Nodes: 0 hot, 1 interlayer/insulation interface, 2 skin side,
    3 battery. Edges (i,j,R). Power injected at node 0.
    Skin node drains to skin_sink via contact_r; battery to ambient."""
    A = cfg.area_m2
    edges = [
        (0, 1, cfg.carrier.resistance(A) + cfg.interlayer.resistance(A)),
        (1, 2, cfg.insulation.resistance(A)),
        (0, 3, cfg.battery_insulation.resistance(A)),
    ]
    caps = [cfg.carrier.capacitance(A),
            cfg.interlayer.capacitance(A) + cfg.insulation.capacitance(A) / 2,
            cfg.insulation.capacitance(A) / 2 + 0.5,   # + skin-side pad, assumed
            8.0]                                        # small cell, assumed J/K
    sinks = {2: (cfg.contact_r, cfg.skin_sink_c),
             3: (cfg.battery_r_to_ambient, cfg.ambient_c)}
    return edges, caps, sinks

def solve_steady(edges, sinks, power_w, n=4, power_node=0, power_by_node=None):
    # Gaussian elimination on conductance matrix
    G = [[0.0]*n for _ in range(n)]; b = [0.0]*n
    if power_by_node:
        for node, w in power_by_node.items(): b[node] += w
    else:
        b[power_node] = power_w
    for i, j, r in edges:
        g = 1.0/r; G[i][i] += g; G[j][j] += g; G[i][j] -= g; G[j][i] -= g
    for i, (r, t) in sinks.items():
        G[i][i] += 1.0/r; b[i] += t/r
    for c in range(n):
        p = max(range(c, n), key=lambda r: abs(G[r][c])); G[c], G[p] = G[p], G[c]; b[c], b[p] = b[p], b[c]
        for r in range(c+1, n):
            f = G[r][c]/G[c][c]
            for k in range(c, n): G[r][k] -= f*G[c][k]
            b[r] -= f*b[c]
    x = [0.0]*n
    for i in reversed(range(n)):
        x[i] = (b[i] - sum(G[i][k]*x[k] for k in range(i+1, n))) / G[i][i]
    return x  # [hot, interface, skin, battery] degC

def simulate_transient(cfg: ThermalConfig, minutes=60.0, dt=0.5):
    edges, caps, sinks = thermal_network(cfg)
    T = [cfg.ambient_c]*4; T[2] = cfg.skin_sink_c
    steps = int(minutes*60/dt); hist = []
    for s in range(steps+1):
        if s % int(60/dt) == 0: hist.append((s*dt/60, *T))
        dT = [0.0]*4; dT[0] += cfg.power_w
        for i, j, r in edges:
            q = (T[i]-T[j])/r; dT[i] -= q; dT[j] += q
        for i, (r, t) in sinks.items(): dT[i] -= (T[i]-t)/r
        T = [T[i] + dt*dT[i]/caps[i] for i in range(4)]
    return hist

def thermal_report():
    rows = []
    for label, ins in [("Kapton 0.1mm", KAPTON(0.0001)), ("Kapton 0.5mm", KAPTON(0.0005)),
                       ("Aerogel 1mm", AEROGEL(0.001)), ("Aerogel 2mm", AEROGEL(0.002)),
                       ("Aerogel 4mm", AEROGEL(0.004))]:
        for p in (0.05, 0.25, 0.5, 1.0):
            cfg = ThermalConfig(power_w=p, insulation=ins)
            edges, _caps, sinks = thermal_network(cfg)
            hot, iface, skin, batt = solve_steady(edges, sinks, p)
            rows.append(dict(insulation=label, power_w=p, hot_c=round(hot,1),
                             skin_c=round(skin,2), battery_c=round(batt,1)))
    # reference values only (not approval): prolonged skin contact comfort
    # discussions often reference ~43 C; Li-ion cells commonly rated to
    # 60 C discharge in datasheets. Both must be qualified by experts.
    return rows


# ------------------------------------------------- ear-pendant thermal model
# Exact layer order (Cagatay, corrected 2026-12-26), outside -> inside:
#   waterproof housing | heat-generating components | PCB |
#   non-heat components | Kapton | battery | waterproof housing
# The earlier model (outer shell -> PCB -> Kapton wrap -> battery ->
# inner housing) was WRONG in order and is superseded.
HOUSING_PLASTIC = lambda d: Layer("Waterproof housing, ABS/PC-like plastic (assumed k=0.20)", 0.20, d, 1100, 1400)
HOUSING_SILICONE = lambda d: Layer("Waterproof housing, silicone (assumed k=0.20)", 0.20, d, 1100, 1460)
HOUSING_TITANIUM = lambda d: Layer("Waterproof housing, titanium-like metal (assumed k=7.0)", 7.0, d, 4500, 520)

@dataclass
class PendantConfig:
    """Ear pendant, exact corrected layer order outside -> inside:
    waterproof housing -> heat-generating components -> PCB ->
    non-heat components -> Kapton -> battery -> waterproof housing
    (skin side). Heat components sit directly at the outer housing
    (heat rejection outward); battery sits between Kapton and the
    inner waterproof housing, close to skin.

    Waterproof also means thermally closed: the housing is a thermal
    resistance in BOTH directions (seal/IP concept, no rating claimed).
    Every number is a labelled ASSUMPTION, not a measurement.
    """
    area_m2: float = 2e-4            # 2 cm^2 pendant face, ASSUMPTION
    power_w: float = 0.25            # total dissipation, swept
    heat_fraction: float = 0.8       # share at heat components, rest at
                                     # non-heat components, ASSUMPTION
    ambient_c: float = 25.0
    ear_sink_c: float = 33.0         # hook/cable bridge sink, ASSUMPTION
    h_eff: float = 12.0              # W/(m^2 K) natural convection +
                                     # radiation, ASSUMPTION (still air)
    outer_area_factor: float = 2.5   # exposed area / face area, ASSUMPTION
    kapton_layers: int = 3           # Kapton layers PCB-side of battery
    kapton_layer_m: float = 50e-6    # film+adhesive per layer, ASSUMPTION
    inner_area_factor: float = 2.5   # exposed inner face+edges / face, ASSUMPTION
    hook_cable_r: float = 1000.0     # K/W hook+cable bridge, ASSUMPTION (small)
    housing: Layer = field(default_factory=lambda: HOUSING_PLASTIC(0.001))
    housing_inner: Layer = field(default_factory=lambda: HOUSING_PLASTIC(0.001))
    heat_to_pcb: Layer = field(default_factory=lambda: PCB(0.0008))
    pcb_to_nonheat: Layer = field(default_factory=lambda: PCB(0.0008))
    nonheat_to_kapton_r: float = 2.0  # K/W interface, ASSUMPTION

def pendant_network(cfg: PendantConfig):
    """Nodes: 0 outer surface (waterproof housing), 1 heat components,
    2 PCB, 3 non-heat components, 4 Kapton, 5 battery, 6 inner surface
    (waterproof housing, skin side). Power split heat/non-heat nodes."""
    A = cfg.area_m2
    kapton = KAPTON(cfg.kapton_layers * cfg.kapton_layer_m)
    r_conv = 1.0 / (cfg.h_eff * cfg.outer_area_factor * A)
    r_conv_inner = 1.0 / (cfg.h_eff * cfg.inner_area_factor * A)
    edges = [
        (0, 1, cfg.housing.resistance(A)),
        (1, 2, cfg.heat_to_pcb.resistance(A)),
        (2, 3, cfg.pcb_to_nonheat.resistance(A)),
        (3, 4, cfg.nonheat_to_kapton_r),
        (4, 5, kapton.resistance(A)),
        (5, 6, cfg.housing_inner.resistance(A)),
    ]
    # No skin contact: both faces to ambient. solve_steady sinks dict
    # holds one sink per node, so hook/cable bridge is folded into the
    # inner-face sink as parallel conductance to a weighted sink temp.
    g_in = 1.0/r_conv_inner; g_hook = 1.0/cfg.hook_cable_r if cfg.hook_cable_r else 0.0
    r_in_eff = 1.0/(g_in+g_hook)
    t_in_eff = (g_in*cfg.ambient_c + g_hook*cfg.ear_sink_c)/(g_in+g_hook)
    sinks = {0: (r_conv, cfg.ambient_c), 6: (r_in_eff, t_in_eff)}
    power = {1: cfg.power_w * cfg.heat_fraction,
             3: cfg.power_w * (1.0 - cfg.heat_fraction)}
    return edges, sinks, (r_conv, r_conv_inner), power

def pendant_steady(cfg: PendantConfig):
    edges, sinks, (r_conv, r_conv_inner), power = pendant_network(cfg)
    outer, heat, pcb, nonheat, kapton_t, batt, inner = solve_steady(
        edges, sinks, cfg.power_w, n=7, power_by_node=power)
    q_out = (outer - cfg.ambient_c) / r_conv
    q_inner = (inner - cfg.ambient_c) / r_conv_inner
    q_hook = (inner - cfg.ear_sink_c) / cfg.hook_cable_r if cfg.hook_cable_r else 0.0
    return dict(power_w=cfg.power_w, kapton_layers=cfg.kapton_layers,
                area_cm2=round(cfg.area_m2 * 1e4, 2),
                housing=cfg.housing.name,
                outer_c=round(outer, 1), heat_c=round(heat, 1),
                pcb_c=round(pcb, 1), nonheat_c=round(nonheat, 1),
                kapton_c=round(kapton_t, 1), battery_c=round(batt, 1),
                inner_c=round(inner, 1),
                heat_outside_w=round(q_out, 3),
                heat_inner_face_w=round(q_inner, 3),
                heat_hook_cable_w=round(q_hook, 4),
                housing_r_k_per_w=round(cfg.housing.resistance(cfg.area_m2), 1),
                kapton_r_k_per_w=round(
                    KAPTON(cfg.kapton_layers * cfg.kapton_layer_m)
                    .resistance(cfg.area_m2), 1),
                convection_r_k_per_w=round(r_conv, 0))

def pendant_report():
    """Sensitivity: power x Kapton layers (default plastic housing),
    plus housing material/thickness, face area, skin contact and
    exposed-area variants at 0.25 W / 3 Kapton layers."""
    rows = []
    for layers in (1, 3, 5, 10, 20):
        for p in (0.05, 0.1, 0.25, 0.5):
            rows.append(pendant_steady(PendantConfig(power_w=p,
                                                     kapton_layers=layers)))
    variants = []
    for label, housing in [
            ("housing plastic 0.5mm", HOUSING_PLASTIC(0.0005)),
            ("housing plastic 1mm (default)", HOUSING_PLASTIC(0.001)),
            ("housing plastic 2mm", HOUSING_PLASTIC(0.002)),
            ("housing silicone 1mm", HOUSING_SILICONE(0.001)),
            ("housing titanium-like 0.5mm", HOUSING_TITANIUM(0.0005))]:
        r = pendant_steady(PendantConfig(housing=housing,
                                         housing_inner=housing))
        r["variant"] = label; variants.append(r)
    for area_cm2 in (1.0, 2.0, 4.0):
        r = pendant_steady(PendantConfig(area_m2=area_cm2 * 1e-4))
        r["variant"] = f"face area {area_cm2} cm2"; variants.append(r)
    for hook_r in (100.0, 1000.0, 10000.0):
        r = pendant_steady(PendantConfig(hook_cable_r=hook_r))
        r["variant"] = f"hook/cable bridge R {hook_r} K/W"; variants.append(r)
    for h in (6.0, 12.0, 20.0):
        r = pendant_steady(PendantConfig(h_eff=h))
        r["variant"] = f"h_eff {h} W/m2K"; variants.append(r)
    for factor in (2.5, 5.0, 10.0):
        r = pendant_steady(PendantConfig(outer_area_factor=factor))
        r["variant"] = f"exposed area x{factor}"; variants.append(r)
    return rows, variants

# ------------------------------------------- realistic operating range
# Design principle (Cagatay, 2026-12-26): stimulation power is very
# small and capped; full device power is never used. Above the
# prescribed operating range the device is outside its measure and
# MAY die (sacrificial element opens) -- fail-safe, not
# fail-operational. That protects components and wearer, provided
# the fail-safe gaps documented in docs/safety-and-risks.md are
# closed by experts. Reference values only, NOT approval:
# ~43 C often cited for prolonged skin contact (here: touch/snag
# reference for the free-hanging housing), ~60 C Li-ion discharge
# reference in many datasheets.
REF_TOUCH_C = 43.0
REF_BATTERY_C = 60.0
OPERATING_LIMIT_W = 0.10   # prescribed continuous design condition
OPERATING_EDGE_W = 0.15    # above: outside prescribed measure

def operating_range_report():
    """Fine sweep of total dissipation in the realistic operating
    range. Total dissipation = capped stimulation share (very small,
    not modelled separately) + electronics overhead. All assumptions
    as in PendantConfig; scenarios below are labelled assumptions,
    not measured device values."""
    rows = []
    for i in range(1, 16):
        p = i / 100.0
        r = pendant_steady(PendantConfig(power_w=p))
        r["margin_touch_k"] = round(REF_TOUCH_C - max(r["outer_c"], r["inner_c"]), 1)
        r["margin_battery_k"] = round(REF_BATTERY_C - r["battery_c"], 1)
        r["zone"] = ("operating" if p <= OPERATING_LIMIT_W
                     else "edge" if p <= OPERATING_EDGE_W else "outside")
        rows.append(r)
    # Duty cycle: mean dissipation = peak*duty (idle neglected,
    # ASSUMPTION). Steady state at mean power is valid only if the
    # cycle period is short vs. the pendant thermal time constant;
    # long bursts approach the continuous-peak temperatures.
    duty = []
    for peak in (0.10, 0.25):
        for d in (0.10, 0.25, 0.50, 1.00):
            mean = peak * d
            r = pendant_steady(PendantConfig(power_w=mean))
            duty.append(dict(peak_w=peak, duty=d, mean_w=round(mean, 4),
                             outer_c=r["outer_c"], battery_c=r["battery_c"],
                             inner_c=r["inner_c"],
                             margin_battery_k=round(REF_BATTERY_C - r["battery_c"], 1)))
    # Overhead scenarios (ASSUMED totals, not measurements): pendant
    # minimum with sensing/control/radio offloaded to a smartwatch
    # vs. everything local in the pendant.
    overhead = []
    for label, p in [("pendant minimum, smartwatch offload (assumed)", 0.02),
                     ("pendant minimum + margin (assumed)", 0.05),
                     ("pendant minimum, pessimistic (assumed)", 0.08),
                     ("all local, optimistic (assumed)", 0.15),
                     ("all local (assumed, outside operating range)", 0.25)]:
        r = pendant_steady(PendantConfig(power_w=p))
        overhead.append(dict(scenario=label, power_w=p, outer_c=r["outer_c"],
                             battery_c=r["battery_c"], inner_c=r["inner_c"],
                             margin_touch_k=round(REF_TOUCH_C - max(r["outer_c"], r["inner_c"]), 1),
                             margin_battery_k=round(REF_BATTERY_C - r["battery_c"], 1)))
    return rows, duty, overhead

# ------------------------------------------------------- protection faults
def protection_monte_carlo(trials=20000, seed=42):
    """Normalised per-unit fault model of the sacrificial-resistor concept.

    Normal operation = 1.0 pu. A fault multiplies drive by F. The
    sacrificial element is *intended* to open after absorbing energy
    E_open (pu*s). Failure modes: opens as intended / fails shorted
    (never opens) / already open before fault (device dead, safe).
    No real voltages/currents: ratios only, to quantify concept gaps.
    """
    rng = random.Random(seed); out = {}
    for label, p_short, redundant in [
            ("single sacrificial element", 0.02, False),
            ("single, pessimistic fail-short 10%", 0.10, False),
            ("two in series (conceptual redundancy)", 0.02, True)]:
        unprotected = 0; energies = []
        for _ in range(trials):
            F = rng.choice([2, 5, 10, 20])          # fault multiplier, assumed set
            e_open = rng.lognormvariate(math.log(0.5), 0.5)  # pu*s, assumed spread
            fails = rng.random() < p_short
            if redundant: fails = fails and (rng.random() < p_short)
            if fails:
                unprotected += 1; energies.append(F * 60.0)  # 60 s until noticed, assumed
            else:
                energies.append(min(e_open, F * 60.0))
        energies.sort()
        out[label] = dict(unprotected_fraction=round(unprotected/trials, 4),
                          median_fault_energy_pu_s=round(energies[trials//2], 2),
                          p99_fault_energy_pu_s=round(energies[int(trials*0.99)], 1))
    return out

# ------------------------------------------- defense-in-depth architecture
# Concept architecture for the expert round (2026-12-26). Layers are
# INDEPENDENT by design requirement: no layer may share the failure
# mode, sensing, or actuation of another, otherwise redundancy is
# theatre. All probabilities/thresholds below are labelled ASSUMPTIONS
# for quantifying the architecture, not component data. Nothing here
# sizes a stimulation circuit or sets stimulation parameters; the
# fault model stays in normalised per-unit quantities.
def defense_in_depth_report(trials=40000, seed=123):
    """Monte-Carlo fault energy under layered protection.

    Fault model as in protection_monte_carlo: fault multiplier F,
    sacrificial element(s) intended to open after E_open pu*s.
    Layers added conceptually:
    - second sacrificial/trenn element in series, with common-cause
      factor beta (shared fate with probability beta, else independent)
    - watchdog/timeout: truncates an unprotected fault's duration
    - independent current+duration limit: caps fault energy at
      energy_cap pu*s regardless of sacrificial-element behaviour
      (must not depend on the same component -- design requirement)
    Metric 'energy_above_10pu_s' uses an arbitrary labelled proxy
    threshold to compare architectures; it is NOT a harm threshold.
    """
    scenarios = [
        dict(name="single element (baseline)", elements=1, p_short=0.02,
             beta=0.0, watchdog_s=None, energy_cap=None),
        dict(name="two in series, independent", elements=2, p_short=0.02,
             beta=0.0, watchdog_s=None, energy_cap=None),
        dict(name="two in series, common-cause beta=0.1", elements=2,
             p_short=0.02, beta=0.1, watchdog_s=None, energy_cap=None),
        dict(name="two in series beta=0.1 + watchdog 5s (assumed)",
             elements=2, p_short=0.02, beta=0.1, watchdog_s=5.0,
             energy_cap=None),
        dict(name="full: two beta=0.1 + watchdog + independent energy cap 2 pu*s (assumed)",
             elements=2, p_short=0.02, beta=0.1, watchdog_s=5.0,
             energy_cap=2.0),
        dict(name="single element, pessimistic p_short=10%", elements=1,
             p_short=0.10, beta=0.0, watchdog_s=None, energy_cap=None),
        dict(name="full architecture, pessimistic p_short=10%", elements=2,
             p_short=0.10, beta=0.1, watchdog_s=5.0, energy_cap=2.0),
    ]
    rows = []
    for sc in scenarios:
        rng = random.Random(seed)
        sac_failed = 0; energies = []
        for _ in range(trials):
            F = rng.choice([2, 5, 10, 20])
            e_open = rng.lognormvariate(math.log(0.5), 0.5)
            if sc["elements"] == 1:
                fails = rng.random() < sc["p_short"]
            elif rng.random() < sc["beta"]:
                fails = rng.random() < sc["p_short"]      # shared fate
            else:
                fails = (rng.random() < sc["p_short"]
                         and rng.random() < sc["p_short"])  # independent
            if fails:
                sac_failed += 1
                duration = sc["watchdog_s"] if sc["watchdog_s"] else 60.0
                energy = F * duration
            else:
                energy = min(e_open, F * 60.0)
            if sc["energy_cap"] is not None:
                energy = min(energy, sc["energy_cap"])
            energies.append(energy)
        energies.sort()
        rows.append(dict(
            scenario=sc["name"], elements=sc["elements"],
            p_short_assumed=sc["p_short"], beta_assumed=sc["beta"],
            watchdog_s_assumed=sc["watchdog_s"],
            energy_cap_pu_s_assumed=sc["energy_cap"],
            sacrificial_failed_fraction=round(sac_failed / trials, 5),
            median_fault_energy_pu_s=round(energies[trials // 2], 2),
            p99_fault_energy_pu_s=round(energies[int(trials * 0.99)], 1),
            p999_fault_energy_pu_s=round(energies[int(trials * 0.999)], 1),
            fraction_energy_above_10pu_s=round(
                sum(1 for e in energies if e > 10.0) / trials, 5)))
    # Self-test at start: detects an already-open / degraded protection
    # element and refuses to start (concept requirement). Prevalence
    # and coverage are labelled assumptions; false refusals are a
    # usability cost, not a safety loss.
    selftest = []
    for coverage in (0.0, 0.90, 0.99):
        prevalence = 0.01      # assumed: 1% of starts with latent defect
        false_refusal = 0.001  # assumed nuisance rate
        selftest.append(dict(
            selftest_coverage_assumed=coverage,
            latent_defect_prevalence_assumed=prevalence,
            undetected_defect_start_fraction=round(
                prevalence * (1.0 - coverage), 5),
            refused_start_fraction=round(
                prevalence * coverage + false_refusal, 5)))
    return rows, selftest

# Pendant thermal capacitances per node [outer housing, heat, PCB,
# non-heat, Kapton, battery, inner housing], J/K -- labelled
# ASSUMPTIONS (small pendant masses), only for transient shape.
PENDANT_CAPS_J_PER_K = [1.5, 0.5, 1.0, 0.5, 0.2, 8.0, 1.5]

def pendant_transient(power_w=0.25, minutes=60.0, dt=0.05,
                      trip_outer_c=None, trip_battery_c=None,
                      idle_w=0.01):
    """Transient pendant temperatures with optional temperature
    shutdown (concept layer): when outer housing or battery crosses
    its assumed trip threshold, dissipation drops to idle_w and
    latches off (no auto-restart -- design requirement). Thresholds
    are labelled assumptions for architecture comparison, NOT
    qualified limits. Ambient start, no skin contact."""
    cfg = PendantConfig(power_w=power_w)
    edges, sinks, _r, power = pendant_network(cfg)
    caps = PENDANT_CAPS_J_PER_K
    T = [cfg.ambient_c] * 7
    peak = list(T); trip_time = None; scale = 1.0
    steps = int(minutes * 60 / dt)
    for s in range(steps + 1):
        peak = [max(p, t) for p, t in zip(peak, T)]
        if trip_time is None and (
                (trip_outer_c is not None and T[0] >= trip_outer_c)
                or (trip_battery_c is not None and T[5] >= trip_battery_c)):
            trip_time = round(s * dt / 60.0, 1)
            scale = idle_w / power_w if power_w else 0.0
        dT = [0.0] * 7
        for node, w in power.items():
            dT[node] += w * scale
        for i, j, r in edges:
            q = (T[i] - T[j]) / r; dT[i] -= q; dT[j] += q
        for i, (r, t) in sinks.items():
            dT[i] -= (T[i] - t) / r
        T = [T[i] + dt * dT[i] / caps[i] for i in range(7)]
    return dict(power_w=power_w, minutes=minutes,
                trip_outer_c_assumed=trip_outer_c,
                trip_battery_c_assumed=trip_battery_c,
                trip_time_min=trip_time,
                peak_outer_c=round(peak[0], 1), peak_heat_c=round(peak[1], 1),
                peak_battery_c=round(peak[5], 1),
                peak_inner_c=round(peak[6], 1),
                final_outer_c=round(T[0], 1),
                final_battery_c=round(T[5], 1))

def temperature_shutdown_report():
    rows = []
    for p in (0.25, 0.5):
        rows.append(pendant_transient(power_w=p))
        rows.append(pendant_transient(power_w=p, trip_outer_c=40.0,
                                      trip_battery_c=45.0))
    return rows

# ------------------------------------------------------------ control loop
def control_sim(gain=1.0, delay_s=20.0, minutes=30.0, dt=0.5, seed=7,
                sensor_noise=0.03, stress_at_min=5.0):
    """Abstract model: noradrenergic load N (state), parasympathetic
    counter-regulation driven by a delayed, noisy pulse-proxy sensor.
    Units are abstract; this tests loop stability, not efficacy."""
    rng = random.Random(seed); steps = int(minutes*60/dt)
    N = 0.3; hist = []; buf = [N]*int(delay_s/dt + 1); overshoot = 0.0; sign_changes = 0; prev = 0.0
    for s in range(steps):
        t = s*dt/60
        stress = 0.9 if t >= stress_at_min else 0.25
        sensed = buf.pop(0) + rng.gauss(0, sensor_noise); buf.append(N)
        u = max(0.0, gain*(sensed - 0.45))          # counter-regulation effort
        dN = (stress - N)/180.0 - 0.030*u*N          # slow load dynamics, assumed
        N = max(0.0, N + dt*dN)
        if t > stress_at_min: overshoot = max(overshoot, N)
        d = N - 0.45
        if prev and d*prev < 0 and t > stress_at_min + 2: sign_changes += 1
        prev = d; hist.append((round(t,2), round(N,3), round(u,3)))
    tail = [h[1] for h in hist[-240:]]
    return dict(gain=gain, delay_s=delay_s, peak_load=round(overshoot,3),
                final_load_mean=round(sum(tail)/len(tail),3),
                final_load_std=round((sum((x-sum(tail)/len(tail))**2 for x in tail)/len(tail))**0.5,3),
                threshold_crossings=sign_changes)

def main():
    ap = argparse.ArgumentParser(); ap.add_argument("--json", action="store_true"); a = ap.parse_args()
    therm = thermal_report(); prot = protection_monte_carlo()
    pend, pend_var = pendant_report()
    ctrl = [control_sim(gain=g, delay_s=d) for g in (0.5, 1.0, 2.0, 4.0) for d in (5.0, 60.0, 180.0)]
    cfg = ThermalConfig(); hist = simulate_transient(cfg)
    op_rows, op_duty, op_overhead = operating_range_report()
    did_rows, did_selftest = defense_in_depth_report()
    temp_shutdown = temperature_shutdown_report()
    result = dict(model_not_measurement=True, operating_range=op_rows,
                  defense_in_depth=did_rows, selftest=did_selftest,
                  temperature_shutdown=temp_shutdown,
                  operating_duty_cycle=op_duty, operating_overhead=op_overhead,
                  pendant_steady=pend,
                  pendant_variants=pend_var, thermal_steady=therm,
                  thermal_transient_default=[dict(min=m, hot=round(h,1), skin=round(s,2), battery=round(b,1))
                                             for m, h, _i, s, b in hist[::10]],
                  protection=prot, control=ctrl)
    if a.json: print(json.dumps(result, indent=1)); return
    print("vagalBrake simulation — MODEL with labelled assumptions, NOT measurement, NOT medical approval\n")
    print("EAR-PENDANT thermal steady state, NO skin contact (hook-hung, face 2cm2, ambient 25C,")
    print("h_eff 12 W/m2K, exposed area x2.5 each face, hook/cable bridge 1000 K/W — all assumed):")
    print("Layer order: waterproof housing | heat components | PCB | non-heat")
    print("components | Kapton | battery | waterproof housing. Both faces to ambient.")
    print(f"{'kap':>4} {'P[W]':>5} {'outer[C]':>8} {'heat[C]':>8} {'pcb[C]':>7} {'nonheat[C]':>10} {'kapton[C]':>9} {'batt[C]':>8} {'inner[C]':>8} {'q_out[W]':>8} {'q_inner[W]':>10}")
    for r in pend: print(f"{r['kapton_layers']:4} {r['power_w']:5} {r['outer_c']:8} {r['heat_c']:8} {r['pcb_c']:7} {r['nonheat_c']:10} {r['kapton_c']:9} {r['battery_c']:8} {r['inner_c']:8} {r['heat_outside_w']:8} {r['heat_inner_face_w']:10}")
    print("REALISTIC OPERATING RANGE (fine sweep, total dissipation; capped")
    print("stimulation share is very small, overhead dominates; references only:")
    print(f"touch ~{REF_TOUCH_C}C, battery ~{REF_BATTERY_C}C, not approval):")
    print(f"{'P[W]':>5} {'zone':>10} {'outer[C]':>8} {'heat[C]':>8} {'batt[C]':>8} {'inner[C]':>8} {'margTouch[K]':>12} {'margBatt[K]':>11}")
    for r in op_rows: print(f"{r['power_w']:5} {r['zone']:>10} {r['outer_c']:8} {r['heat_c']:8} {r['battery_c']:8} {r['inner_c']:8} {r['margin_touch_k']:12} {r['margin_battery_k']:11}")
    print(f"Design condition: continuous total <= {OPERATING_LIMIT_W} W; "
          f"{OPERATING_LIMIT_W}-{OPERATING_EDGE_W} W edge; above = outside prescribed")
    print("measure, fail-safe (sacrificial element may open, device may die).\n")
    print("Duty cycle (mean power, idle neglected, short cycle assumed):")
    for d in op_duty: print(f"  peak {d['peak_w']}W duty {d['duty']:.0%} mean {d['mean_w']}W: "
                            f"outer {d['outer_c']}C battery {d['battery_c']}C inner {d['inner_c']}C")
    print("Overhead scenarios (assumed totals, not measurements):")
    for o in op_overhead: print(f"  {o['scenario']}: {o['power_w']}W outer {o['outer_c']}C "
                                f"battery {o['battery_c']}C inner {o['inner_c']}C")
    print()
    print("Waterproof housing is a thermal resistance in both directions; thin")
    print("Kapton is a weak thermal resistance. See simulation/README.md.\n")
    print("THERMAL steady state (skin sink 33C, ambient 25C, area 4cm2, all assumed):")
    print(f"{'insulation':16} {'P[W]':>5} {'hot[C]':>7} {'skin[C]':>8} {'battery[C]':>10}")
    for r in therm: print(f"{r['insulation']:16} {r['power_w']:5} {r['hot_c']:7} {r['skin_c']:8} {r['battery_c']:10}")
    print("\nReference only: ~43C often cited for prolonged skin contact; Li-ion datasheets")
    print("often rate discharge to 60C. Experts must qualify real limits.\n")
    print("PROTECTION fault model (per-unit ratios, assumed failure rates):")
    for k, v in prot.items(): print(f"  {k}: unprotected {v['unprotected_fraction']:.1%}, "
                                     f"median fault energy {v['median_fault_energy_pu_s']} pu*s, p99 {v['p99_fault_energy_pu_s']}")
    print("\nDEFENSE-IN-DEPTH architecture (per-unit fault energy, assumed")
    print("failure rates/thresholds; >10 pu*s is an architecture-comparison")
    print("proxy, NOT a harm threshold):")
    for r in did_rows:
        print(f"  {r['scenario']}: sacrificial failed "
              f"{r['sacrificial_failed_fraction']:.3%}, median "
              f"{r['median_fault_energy_pu_s']} pu*s, p99 "
              f"{r['p99_fault_energy_pu_s']}, p99.9 "
              f"{r['p999_fault_energy_pu_s']}, >10pu*s "
              f"{r['fraction_energy_above_10pu_s']:.3%}")
    print("Self-test at start (assumed latent-defect prevalence 1%):")
    for r in did_selftest:
        print(f"  coverage {r['selftest_coverage_assumed']:.0%}: undetected "
              f"defect starts {r['undetected_defect_start_fraction']:.3%}, "
              f"refused starts {r['refused_start_fraction']:.3%}")
    print("Temperature shutdown, transient 60 min (assumed trip outer "
          "40C / battery 45C, latched off to idle, thresholds NOT qualified):")
    for r in temp_shutdown:
        print(f"  {r['power_w']}W trip={r['trip_time_min']} min: peak outer "
              f"{r['peak_outer_c']}C, peak battery {r['peak_battery_c']}C, "
              f"peak inner {r['peak_inner_c']}C, final battery "
              f"{r['final_battery_c']}C")
    print("\nCONTROL loop (abstract units, stability only, no efficacy claim):")
    for c in ctrl: print(f"  gain {c['gain']} delay {c['delay_s']}s: peak {c['peak_load']}, "
                          f"final {c['final_load_mean']}±{c['final_load_std']}, crossings {c['threshold_crossings']}")

if __name__ == "__main__":
    main()
