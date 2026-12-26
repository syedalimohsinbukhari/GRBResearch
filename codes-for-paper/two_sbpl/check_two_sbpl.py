"""Numerical checks of the 2SBPL library used by RMFIT (run through ``rmfit_2sbpl.sh --check``)."""

import ctypes
import math
from pathlib import Path

LIB = ctypes.CDLL(str(Path(__file__).parent / "libtwosbpl.so"))
FUNC = LIB.mfit_user_func_a_
FUNC.restype = ctypes.c_float
N2 = 2.69


def model(energy, alpha1, e_break, alpha2, e_peak, beta, amp=0.05):
    """2SBPL photon flux from the C library, with the default smoothness and pivot."""
    params = (ctypes.c_float * 10)(amp, alpha1, e_break, alpha2, e_peak, beta, 0, 0, 0, 0)
    return FUNC(ctypes.byref(ctypes.c_float(energy)), params)


def slope(energy, *params):
    """Logarithmic slope of the photon spectrum at ``energy``."""
    step = 1.02
    return math.log(model(energy * step, *params) / model(energy / step, *params)) / (2 * math.log(step))


def sbpl(energy, alpha, e_peak, beta):
    """Single-break SBPL of Ravasio et al. (2018), eqs. 1 and 2, with unit amplitude."""
    e_j = e_peak * (-(alpha + 2) / (beta + 2)) ** (1 / ((beta - alpha) * N2))
    return ((energy / e_j) ** (-alpha * N2) + (energy / e_j) ** (-beta * N2)) ** (-1 / N2)


def report(name, got, expected, tolerance):
    ok = abs(got - expected) <= tolerance
    print(f"{'ok  ' if ok else 'FAIL'} {name}: {got:.5g} (expected {expected:.5g})")
    return ok


def main():
    synch = (-0.67, 50.0, -1.5, 1000.0, -2.5)
    grid = [10 ** (1 + 4 * i / 100_000) for i in range(100_001)]
    results = [
        report("flux at the pivot", model(100, *synch), 0.05, 1e-6),
        report("slope below the break", slope(1, *synch), -0.67, 0.002),
        report("slope between break and peak, far apart", slope(350, -0.67, 2.0, -1.5, 60_000.0, -2.5), -1.5, 0.002),
        report("slope above the peak", slope(1e6, *synch), -2.5, 0.002),
        report("nu F_nu peak [keV]", max(grid, key=lambda e: e * e * model(e, *synch)), 1000.0, 2.0),
    ]
    # Equal low-energy slopes must give the single-break function at any E_break.
    energies = [10 ** (0.9 + 0.1 * i) for i in range(38)]
    norm = 0.05 / sbpl(100, -1.0, 500, -2.4)
    worst = max(abs(model(e, -1.0, 60.0, -1.0, 500.0, -2.4) / (norm * sbpl(e, -1.0, 500, -2.4)) - 1) for e in energies)
    results.append(report("largest deviation from SBPL when alpha1 = alpha2", worst, 0.0, 1e-5))
    finite = all(math.isfinite(model(e, *synch)) and model(e, *synch) >= 0 for e in (1, 8, 4e4, 1e7, 1e8))
    print(f"{'ok  ' if finite else 'FAIL'} finite and non-negative from 1 keV to 100 GeV")
    frozen = model(3000, -0.67, 50.0, -1.5, 1000.0, -1.5) == model(3000, -0.67, 50.0, -1.5, 1000.0, -1.9)
    print(f"{'ok  ' if frozen else 'FAIL'} no dependence on beta above its limit")
    if not (all(results) and finite and frozen):
        raise SystemExit(1)


if __name__ == "__main__":
    main()
