"""Chapter 11: empirical confinement scalings and what they say about machine size (MIT).

Run:  python3 derivations/chapters/ch11_scaling.py
      -> derivations/build/plotdata/ch11_scaling.json

Scalings (thermal energy confinement time, s; MA, T, 10^19 m^-3, MW, m, amu):
    IPB98(y,2)  tau_E = 0.0562 I^0.93 B^0.15 n^0.41 P^-0.69 R^1.97 eps^0.58 kappa^0.78 M^0.19
                ITER Physics Basis, Nucl. Fusion 39, 2175 (1999), eq. (20), doi:10.1088/0029-5515/39/12/302
    ISS04       tau_E = 0.134 a^2.28 R^0.64 P^-0.61 n^0.54 B^0.84 iota^0.41
                Yamada et al., Nucl. Fusion 45, 1684 (2005), doi:10.1088/0029-5515/45/12/024

Steps (stated assumptions):
1. Loss power P = W / tau_E with W = 3 n T V, V = 2 pi^2 R a^2 kappa (T_e = T_i, n_e = n).
   Eliminating P: tau_E^(1 + alpha_P) = C ... W^alpha_P, alpha_P = -0.69 (tokamak), -0.61 (stellarator).
2. Dimensionless form (fixed eps, kappa): rho* = rho_i / a ~ sqrt(M T) / (B a), beta ~ n T / B^2,
   nu* ~ n q R / T^2, q ~ eps^2 R B / I; Omega_i tau_E ~ B tau_E / M.
3. Size at fixed engineering limits: tokamak at fixed q, Greenwald fraction n = f_G I / (pi a^2)
   and T; stellarator at fixed iota, aspect ratio and n ~ B (density limit and ECRH cut-off
   both rise with B). Then n T tau_E ~ R^x B^y and P_fus ~ n^2 V.
"""
import json
from pathlib import Path

import sympy as sp

ROOT = Path(__file__).resolve().parents[2]
OUT = ROOT / "derivations/build/plotdata/ch11_scaling.json"

IPB98 = dict(C=0.0562, I=0.93, B=0.15, n=0.41, P=-0.69, R=1.97, eps=0.58, kappa=0.78, M=0.19)
ISS04 = dict(C=0.134, a=2.28, R=0.64, P=-0.61, n=0.54, B=0.84, iota=0.41)

I, B, n, T, R, M, a, P, tau = sp.symbols("I B n T R M a P tau", positive=True)
eps, kappa, q, fG, iota = sp.symbols("epsilon kappa q f_G iota", positive=True)


def exponents(expr, variables):
    """Exponents of a monomial in the given symbols."""
    log = sp.expand_log(sp.log(expr), force=True)
    return {str(v): sp.nsimplify(sp.diff(log, v) * v, rational=True) for v in variables}


def tokamak_tau():
    """IPB98(y,2) with P = W / tau eliminated; W ~ n T R^3 at fixed eps, kappa."""
    r = {k: sp.nsimplify(v) for k, v in IPB98.items() if k != "C"}
    W = n * T * R**3
    rest = I**r["I"] * B**r["B"] * n**r["n"] * R**r["R"] * M**r["M"]
    # tau = rest * (W/tau)^aP  =>  tau^(1 + aP) = rest * W^aP
    return sp.powsimp((rest * W**r["P"]) ** (1 / (1 + r["P"])), force=True)


def stellarator_tau():
    """ISS04 with P = W / tau eliminated; a = eps R, W ~ n T R^3 at fixed eps."""
    r = {k: sp.nsimplify(v) for k, v in ISS04.items() if k != "C"}
    W = n * T * R**3
    rest = R**(r["a"] + r["R"]) * n**r["n"] * B**r["B"]
    return sp.powsimp((rest * W**r["P"]) ** (1 / (1 + r["P"])), force=True)


def dimensionless(tau_expr):
    """Exponents of Omega tau = B tau / M in rho*, beta, nu*, q, M and the leftover R.

    Engineering set (I, B, n, T, R, M) -> (rho*, beta, nu*, q, M, R): solve the linear
    system of log exponents.
    """
    eng = [I, B, n, T, R, M]
    groups = {
        "rho*": sp.sqrt(M * T) / (B * R),       # a ~ R at fixed eps
        "beta": n * T / B**2,
        "nu*": n * (R * B / I) * R / T**2,      # q ~ R B / I at fixed eps
        "q": R * B / I,
        "M": M,
        "R": R,
    }
    A = sp.Matrix([[exponents(g, eng)[str(v)] for v in eng] for g in groups.values()])
    target = sp.Matrix([[exponents(B * tau_expr / M, eng)[str(v)] for v in eng]])
    x = target * A.inv()
    return {name: float(x[i]) for i, name in enumerate(groups)}


def size_scaling():
    """n T tau_E ~ R^x B^y and P_fus ~ R^u B^v at fixed limits and temperature."""
    tok = tokamak_tau()
    I_q = R * B / q                     # q ~ eps^2 R B / I, eps fixed
    n_G = fG * I_q / R**2               # n_G = I / (pi a^2)
    tok_ntt = sp.powsimp((n * T * tok).subs(n, n_G).subs(I, I_q), force=True)
    tok_pf = (n**2 * R**3).subs(n, n_G).subs(I, I_q)
    stel = stellarator_tau()
    n_B = B                             # n ~ B at fixed fraction of the density limit
    stel_ntt = sp.powsimp((n * T * stel).subs(n, n_B), force=True)
    stel_pf = (n**2 * R**3).subs(n, n_B)
    out = {}
    for name, ntt, pf in (("tokamak", tok_ntt, tok_pf), ("stellarator", stel_ntt, stel_pf)):
        e = exponents(ntt, [R, B])
        f = exponents(pf, [R, B])
        out[name] = {"nTtau_R": float(e["R"]), "nTtau_B": float(e["B"]),
                     "Pfus_R": float(f["R"]), "Pfus_B": float(f["B"]),
                     # fixed n T tau_E (same Q): R ~ B^(-y/x)
                     "R_vs_B": float(-e["B"] / e["R"])}
    return out


def main():
    tok = tokamak_tau()
    stel = stellarator_tau()
    tok_e = {k: float(v) for k, v in exponents(tok, [I, B, n, T, R, M]).items()}
    stel_e = {k: float(v) for k, v in exponents(stel, [B, n, T, R]).items()}
    dim = dimensionless(tok)
    size = size_scaling()
    # Checks: P eliminated exactly; IPB98 power-law in T: tau ~ T^(aP/(1+aP)).
    assert abs(tok_e["T"] - (-0.69 / 0.31)) < 1e-12
    assert abs(stel_e["T"] - (-0.61 / 0.39)) < 1e-12
    # Published dimensionless form (ITER Physics Basis 1999, eq. 21 region):
    # B tau ~ rho*^-2.70 beta^-0.90 nu*^-0.01 q^-3.0; reproduce to two digits.
    assert abs(dim["rho*"] + 2.70) < 0.01 and abs(dim["beta"] + 0.90) < 0.01
    assert abs(dim["q"] + 3.0) < 0.05 and abs(dim["nu*"] + 0.01) < 0.01
    data = {"tokamak_tau_selfconsistent": tok_e, "stellarator_tau_selfconsistent": stel_e,
            "ipb98_dimensionless": dim, "size": size, "IPB98": IPB98, "ISS04": ISS04}
    OUT.parent.mkdir(parents=True, exist_ok=True)
    OUT.write_text(json.dumps(data, indent=2) + "\n")
    print(json.dumps(data, indent=2))


if __name__ == "__main__":
    main()
