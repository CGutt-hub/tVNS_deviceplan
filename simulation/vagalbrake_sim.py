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

def solve_steady(edges, sinks, power_w, n=4, power_node=0):
    # Gaussian elimination on conductance matrix
    G = [[0.0]*n for _ in range(n)]; b = [0.0]*n; b[power_node] = power_w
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
@dataclass
class PendantConfig:
    """Ear-pendant form factor (Cagatay, 2026-12-26): the pendant holds
    the electronics; the outward-facing side is the heat-generating /
    heat-rejecting side, the inward side is not heat-generating because
    the battery sits there. The PCB is additionally wrapped in Kapton
    on the battery-facing side.

    Layer order outside -> inside:
      outer surface (convection+radiation to ambient)
      -> outer shell -> PCB (power injected here)
      -> Kapton wrap (n layers) -> battery
      -> inner housing -> inner surface (contact to skin sink)

    Every number is a labelled ASSUMPTION, not a measurement.
    """
    area_m2: float = 2e-4            # 2 cm^2 pendant face, ASSUMPTION
    power_w: float = 0.25            # PCB dissipation, swept
    ambient_c: float = 25.0
    skin_sink_c: float = 33.0        # skin surface boundary, ASSUMPTION
    h_eff: float = 12.0              # W/(m^2 K) natural convection +
                                     # radiation, ASSUMPTION (still air)
    outer_area_factor: float = 2.5   # total exposed area / face area
                                     # (both sides + edges), ASSUMPTION
    kapton_wraps: int = 3            # layers on battery-facing PCB side
    kapton_layer_m: float = 50e-6    # film+adhesive per wrap, ASSUMPTION
    skin_contact_r: float = 15.0     # K/W pendant-to-ear contact,
                                     # ASSUMPTION (poorer than a patch;
                                     # pendant contact is intermittent)
    outer_shell: Layer = field(default_factory=lambda: SILICONE(0.0005))
    inner_housing: Layer = field(default_factory=lambda: SILICONE(0.001))

def pendant_network(cfg: PendantConfig):
    """Nodes: 0 outer surface, 1 PCB, 2 battery, 3 inner surface.
    Power injected at node 1. Outer surface drains to ambient by
    convection/radiation; inner surface drains to the skin sink."""
    A = cfg.area_m2
    kapton = KAPTON(cfg.kapton_wraps * cfg.kapton_layer_m)
    r_conv = 1.0 / (cfg.h_eff * cfg.outer_area_factor * A)
    edges = [
        (0, 1, cfg.outer_shell.resistance(A)),
        (1, 2, kapton.resistance(A)),
        (2, 3, cfg.inner_housing.resistance(A)),
    ]
    sinks = {0: (r_conv, cfg.ambient_c),
             3: (cfg.skin_contact_r, cfg.skin_sink_c)}
    return edges, sinks, r_conv

def pendant_steady(cfg: PendantConfig):
    edges, sinks, r_conv = pendant_network(cfg)
    outer, pcb, batt, inner = solve_steady(edges, sinks, cfg.power_w,
                                           power_node=1)
    q_out = (outer - cfg.ambient_c) / r_conv          # W rejected outside
    q_skin = (inner - cfg.skin_sink_c) / cfg.skin_contact_r
    return dict(power_w=cfg.power_w, kapton_wraps=cfg.kapton_wraps,
                area_cm2=round(cfg.area_m2 * 1e4, 2),
                outer_c=round(outer, 1), pcb_c=round(pcb, 1),
                battery_c=round(batt, 1), inner_c=round(inner, 1),
                heat_outside_w=round(q_out, 3),
                heat_to_skin_w=round(q_skin, 3),
                kapton_r_k_per_w=round(
                    KAPTON(cfg.kapton_wraps * cfg.kapton_layer_m)
                    .resistance(cfg.area_m2), 1),
                convection_r_k_per_w=round(r_conv, 0))

def pendant_report():
    """Sensitivity: power x Kapton wraps (default geometry), plus
    face-area and skin-contact variants at 0.25 W / 3 wraps."""
    rows = []
    for wraps in (1, 3, 5, 10, 20):
        for p in (0.05, 0.1, 0.25, 0.5):
            rows.append(pendant_steady(PendantConfig(power_w=p,
                                                     kapton_wraps=wraps)))
    variants = []
    for area_cm2 in (1.0, 2.0, 4.0):
        r = pendant_steady(PendantConfig(area_m2=area_cm2 * 1e-4))
        r["variant"] = f"face area {area_cm2} cm2"; variants.append(r)
    for skin_r in (8.0, 15.0, 40.0, 100.0):
        r = pendant_steady(PendantConfig(skin_contact_r=skin_r))
        r["variant"] = f"skin contact R {skin_r} K/W"; variants.append(r)
    for factor in (2.5, 5.0, 10.0):
        r = pendant_steady(PendantConfig(outer_area_factor=factor))
        r["variant"] = f"exposed area x{factor}"; variants.append(r)
    return rows, variants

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
    result = dict(model_not_measurement=True, pendant_steady=pend,
                  pendant_variants=pend_var, thermal_steady=therm,
                  thermal_transient_default=[dict(min=m, hot=round(h,1), skin=round(s,2), battery=round(b,1))
                                             for m, h, _i, s, b in hist[::10]],
                  protection=prot, control=ctrl)
    if a.json: print(json.dumps(result, indent=1)); return
    print("vagalBrake simulation — MODEL with labelled assumptions, NOT measurement, NOT medical approval\n")
    print("EAR-PENDANT thermal steady state (face 2cm2, ambient 25C, skin sink 33C,")
    print("h_eff 12 W/m2K, exposed area x2.5, skin contact 15 K/W — all assumed):")
    print(f"{'wraps':>5} {'P[W]':>5} {'outer[C]':>8} {'pcb[C]':>7} {'batt[C]':>8} {'inner[C]':>8} {'q_out[W]':>8} {'q_skin[W]':>9}")
    for r in pend: print(f"{r['kapton_wraps']:5} {r['power_w']:5} {r['outer_c']:8} {r['pcb_c']:7} {r['battery_c']:8} {r['inner_c']:8} {r['heat_outside_w']:8} {r['heat_to_skin_w']:9}")
    print("Kapton is an electrical insulator and heat-resistant, but thin wraps are")
    print("a weak thermal resistance; most heat still flows inward to the skin sink")
    print("because small-area natural convection is poor. See simulation/README.md.\n")
    print("THERMAL steady state (skin sink 33C, ambient 25C, area 4cm2, all assumed):")
    print(f"{'insulation':16} {'P[W]':>5} {'hot[C]':>7} {'skin[C]':>8} {'battery[C]':>10}")
    for r in therm: print(f"{r['insulation']:16} {r['power_w']:5} {r['hot_c']:7} {r['skin_c']:8} {r['battery_c']:10}")
    print("\nReference only: ~43C often cited for prolonged skin contact; Li-ion datasheets")
    print("often rate discharge to 60C. Experts must qualify real limits.\n")
    print("PROTECTION fault model (per-unit ratios, assumed failure rates):")
    for k, v in prot.items(): print(f"  {k}: unprotected {v['unprotected_fraction']:.1%}, "
                                     f"median fault energy {v['median_fault_energy_pu_s']} pu*s, p99 {v['p99_fault_energy_pu_s']}")
    print("\nCONTROL loop (abstract units, stability only, no efficacy claim):")
    for c in ctrl: print(f"  gain {c['gain']} delay {c['delay_s']}s: peak {c['peak_load']}, "
                          f"final {c['final_load_mean']}±{c['final_load_std']}, crossings {c['threshold_crossings']}")

if __name__ == "__main__":
    main()
