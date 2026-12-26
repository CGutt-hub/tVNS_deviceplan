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

from vagalbrake_sim import PendantConfig, pendant_steady, pendant_report

def test_pendant_energy_balance():
    r = pendant_steady(PendantConfig(power_w=0.25, kapton_layers=3))
    assert abs(r["heat_outside_w"] + r["heat_inner_face_w"] + r["heat_hook_cable_w"] - 0.25) < 0.002

def test_pendant_kapton_wrap_weak_for_battery():
    # Central honest finding: more wraps barely cool the battery in
    # steady state (no skin sink; both faces convect to ambient),
    # while the PCB gets hotter.
    few = pendant_steady(PendantConfig(power_w=0.5, kapton_layers=1))
    many = pendant_steady(PendantConfig(power_w=0.5, kapton_layers=10))
    assert many["battery_c"] < few["battery_c"]
    assert few["battery_c"] - many["battery_c"] < 2.0
    assert many["pcb_c"] > few["pcb_c"] + 2.0

def test_pendant_no_skin_sink_both_faces_to_ambient():
    # Hook-hung, no skin contact: both faces reject to ambient,
    # hook/cable bridge negligible at assumed 1000 K/W.
    r = pendant_steady(PendantConfig(power_w=0.25, kapton_layers=3))
    assert r["heat_outside_w"] > 0.05 and r["heat_inner_face_w"] > 0.05
    assert abs(r["heat_hook_cable_w"]) < 0.02
    assert r["inner_c"] > 30.0  # hotter than old skin-sink model (35.3 inner was sink-cooled; now ambient only)

def test_pendant_larger_area_cooler():
    small = pendant_steady(PendantConfig(area_m2=1e-4))
    big = pendant_steady(PendantConfig(area_m2=4e-4))
    assert big["outer_c"] < small["outer_c"]
    assert big["battery_c"] < small["battery_c"]

def test_pendant_report_shape():
    rows, variants = pendant_report()
    assert len(rows) == 20 and len(variants) == 17


def test_pendant_exact_layer_order_temperatures():
    # Corrected order: housing | heat | PCB | non-heat | Kapton |
    # battery | housing. At 0.25W heat node is hottest, battery
    # cooler than Kapton, inner surface coolest inside.
    r = pendant_steady(PendantConfig(power_w=0.25, kapton_layers=3))
    assert r["heat_c"] > r["pcb_c"] > r["nonheat_c"] > r["kapton_c"] > r["battery_c"] > r["inner_c"]
    assert r["outer_c"] < r["heat_c"]

def test_pendant_thicker_housing_traps_heat():
    from vagalbrake_sim import HOUSING_PLASTIC, HOUSING_TITANIUM
    thin = pendant_steady(PendantConfig(housing=HOUSING_PLASTIC(0.0005), housing_inner=HOUSING_PLASTIC(0.0005)))
    thick = pendant_steady(PendantConfig(housing=HOUSING_PLASTIC(0.002), housing_inner=HOUSING_PLASTIC(0.002)))
    metal = pendant_steady(PendantConfig(housing=HOUSING_TITANIUM(0.0005), housing_inner=HOUSING_TITANIUM(0.0005)))
    assert thick["battery_c"] > thin["battery_c"] + 3.0
    assert metal["battery_c"] < thin["battery_c"]

from vagalbrake_sim import operating_range_report, OPERATING_LIMIT_W

def test_operating_range_sweep_and_margins():
    rows, duty, overhead = operating_range_report()
    assert len(rows) == 15
    assert rows[0]["power_w"] == 0.01 and rows[-1]["power_w"] == 0.15
    # monotonic heating, positive margins throughout operating range
    assert all(b["battery_c"] > a["battery_c"] for a, b in zip(rows, rows[1:]))
    assert all(r["margin_touch_k"] > 0 and r["margin_battery_k"] > 0 for r in rows)
    at_limit = [r for r in rows if r["power_w"] == OPERATING_LIMIT_W][0]
    assert at_limit["zone"] == "operating" and at_limit["battery_c"] < 40.0
    assert rows[-1]["zone"] == "edge"

def test_operating_duty_cycle_mean_power():
    rows, duty, overhead = operating_range_report()
    quarter = [d for d in duty if d["peak_w"] == 0.25 and d["duty"] == 0.25][0]
    assert abs(quarter["mean_w"] - 0.0625) < 1e-9
    continuous = [d for d in duty if d["peak_w"] == 0.25 and d["duty"] == 1.0][0]
    assert quarter["battery_c"] < continuous["battery_c"] - 10.0

def test_operating_overhead_offload_cooler():
    rows, duty, overhead = operating_range_report()
    assert overhead[0]["battery_c"] < overhead[-1]["battery_c"]
    assert overhead[0]["margin_battery_k"] > 25.0

from vagalbrake_sim import defense_in_depth_report, pendant_transient

def test_defense_in_depth_redundancy_and_common_cause():
    rows, selftest = defense_in_depth_report(trials=20000)
    by = {r["scenario"]: r for r in rows}
    single = by["single element (baseline)"]["sacrificial_failed_fraction"]
    indep = by["two in series, independent"]["sacrificial_failed_fraction"]
    beta = by["two in series, common-cause beta=0.1"]["sacrificial_failed_fraction"]
    assert indep < beta < single
    assert indep < 0.002  # ~p^2 at assumed p=2%

def test_defense_in_depth_independent_cap_bounds_tail():
    rows, selftest = defense_in_depth_report(trials=20000)
    full = [r for r in rows if r["scenario"].startswith("full:")][0]
    assert full["p999_fault_energy_pu_s"] <= 2.0
    assert full["fraction_energy_above_10pu_s"] == 0.0
    pess = [r for r in rows if "pessimistic" in r["scenario"]][-1]
    assert pess["p999_fault_energy_pu_s"] <= 2.0

def test_selftest_coverage_reduces_undetected_starts():
    rows, selftest = defense_in_depth_report(trials=2000)
    assert selftest[0]["undetected_defect_start_fraction"] > \
        selftest[1]["undetected_defect_start_fraction"] > \
        selftest[2]["undetected_defect_start_fraction"]

def test_temperature_shutdown_caps_peaks_and_latches():
    hot = pendant_transient(power_w=0.5, minutes=60)
    guarded = pendant_transient(power_w=0.5, minutes=60,
                                trip_outer_c=40.0, trip_battery_c=45.0)
    assert guarded["trip_time_min"] is not None
    assert guarded["peak_outer_c"] <= 40.5
    assert guarded["peak_battery_c"] < hot["peak_battery_c"] - 15.0
    assert guarded["final_battery_c"] < guarded["peak_battery_c"]
