import math, sys, os
sys.path.insert(0, os.path.join(os.path.dirname(__file__), ".."))
from vagalbrake_sim import (Layer, ThermalConfig, thermal_network, solve_steady,
                            simulate_transient, protection_monte_carlo, control_sim, AEROGEL, KAPTON)

def test_warmup_single_layer_analytic():
    # ΔT = Q * d/(k*A)
    lay = Layer("x", k=0.02, thickness_m=0.002, rho=150, cp=1000)
    assert abs(lay.resistance(4e-4) - 0.002/(0.02*4e-4)) < 1e-9
    assert abs(0.25 * lay.resistance(4e-4) - 62.5) < 1e-9

def test_warmup_rc_transient_matches_analytic():
    # one node, R to sink, C: T(t)=Tinf(1-exp(-t/RC)) via network solver path
    cfg = ThermalConfig(power_w=0.25)
    hist = simulate_transient(cfg, minutes=120)
    edges, caps, sinks = thermal_network(cfg)
    steady = solve_steady(edges, sinks, cfg.power_w)
    last = hist[-1]
    assert abs(last[1] - steady[0]) < 0.5      # hot converges to steady
    assert abs(last[3] - steady[2]) < 0.2      # skin converges
    assert abs(last[4] - steady[3]) < 0.5      # battery converges

def test_energy_balance_steady():
    cfg = ThermalConfig(power_w=0.5)
    edges, caps, sinks = thermal_network(cfg)
    T = solve_steady(edges, sinks, 0.5)
    out = sum((T[i]-t)/r for i, (r, t) in sinks.items())
    assert abs(out - 0.5) < 1e-9

def test_insulation_ordering():
    def skin(ins):
        cfg = ThermalConfig(power_w=0.5, insulation=ins)
        e, c, s = thermal_network(cfg); return solve_steady(e, s, 0.5)[2]
    assert skin(KAPTON(0.0001)) > skin(AEROGEL(0.002)) > skin(AEROGEL(0.004))

def test_battery_cooler_than_hot():
    cfg = ThermalConfig(power_w=1.0)
    e, c, s = thermal_network(cfg); T = solve_steady(e, s, 1.0)
    assert T[3] < T[0] and T[2] < T[0]

def test_protection_redundancy_helps():
    r = protection_monte_carlo(trials=4000)
    single = r["single sacrificial element"]["unprotected_fraction"]
    red = r["two in series (conceptual redundancy)"]["unprotected_fraction"]
    assert red < single

def test_control_high_gain_delay_oscillates_more():
    calm = control_sim(gain=0.5, delay_s=5)
    wild = control_sim(gain=4.0, delay_s=60)
    assert wild["final_load_std"] >= calm["final_load_std"]

def test_control_reduces_load_vs_no_control():
    off = control_sim(gain=0.0, delay_s=5)
    on = control_sim(gain=1.0, delay_s=5)
    assert on["final_load_mean"] < off["final_load_mean"]
