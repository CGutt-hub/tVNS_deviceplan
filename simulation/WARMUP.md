# Curriculum warm-up (2026-12-26)

Reduced, verifiable sub-problem before production: a single thermal
resistance R = d/(k·A) with heat flow Q must give ΔT = Q·R analytically,
and the RC transient of one node must match T(t) = T∞(1−e^(−t/RC)).

Rubric: analytic vs. numeric agreement < 1e-6 relative (steady) and
< 1e-3 (transient, explicit Euler with small dt); energy balance closes;
no parameter presented as measured fact.

Result: implemented as `tests/test_warmup.py`; see test run in README.
Failure patterns carried into production: (1) silent unit errors
(mm vs. m), (2) boundary conditions hidden in code, (3) simulation
output phrased as measurement, (4) safety margins phrased as approval.
