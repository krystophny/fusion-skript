# From experiments to power plants — live route

Chapter 11. Canonical source: `slides/11-experiments-to-power-plants.typ`.
Course structure: `Nextcloud/lv/fusion/PLAN.md`.

Lecture 8 (2026-12-01) answers the last three questions of the 2025 catalogue (Chapter 10 "From T3
to ITER"): operating space in I_p–n, D–T experiments and scaling to a power plant, stellarators
against tokamaks. Pages carry figures, formulas and names only (Chris, 2026-12-01); no titles,
except the stellarator problem pages, whose title states the problem.

Derivation: `derivations/chapters/ch11_scaling.py` (IPB98(y,2) and ISS04 with P = W/tau_E
eliminated, dimensionless IPB98 exponents, size scaling at fixed q, n/n_G, T and for n ~ B).
Figures: `slides/figures_power_plants.py`. Photo provenance: `slides/photos/power-plants/credits.md`.

| Page | Content | Lecturer cue |
|---|---|---|
| 2 | 11.1 Hugill diagram, 4 steps | q* > 2, Greenwald line n R/B = 15.9 (1+kappa^2)/2 / q*, low-density band (schematic), JET 42976, ITER, SPARC |
| 3 | Widget `operating` | I_p–n for AUG, JET, ITER, SPARC: q95 = 2, n_G, Troyon at T, H-mode from Martin 2008 P_LH and Ryter 2014 n_min |
| 4 | Widget `disruption` | MILCA operating point, as in deck 05 |
| 5 | 11.2 D–T records | P_fus against duration with lines of equal energy; JET 1997 16.1 MW, DTE2 59 MJ, DTE3 69.26 MJ in 5.2 s; SPARC, ITER, plant designs |
| 6 | Scalings, 3 steps | IPB98(y,2), ISS04, Lawson 4.4 bar s |
| 7 | Consequences, 4 steps | tau_E ~ I^3 at P = W/tau; Omega tau ~ rho*^-2.69 beta^-0.90 nu*^-0.01 q^-2.99; n T tau ~ R^2.58 B^3.58, R ~ B^-1.39 |
| 8 | n T tau_E against year | Wurzel and Hsu 2022 |
| 9 | Widget `sizing` | Q in the B–R plane from IPB98 or ISS04; JET, ITER, SPARC, ARC, EU-DEMO; W7-X, HELIAS 5-B |
| 10 | Widget `popcon` | operating point in n–T |
| 11 | 11.3 Advantages and disadvantages, 7 steps | colours: green advantages, orange disadvantages (2025 list extended) |
| 12 | Shown by optimisation | W7-X neoclassical (Beidler 2021), HSX, W7-X 1.3 GJ (2023), 1.8 GJ and long-pulse triple product (2025, joint with JET), LHD beta 5.1 % |
| 13 | Coming years | announced plans only |
| 14–22 | Problems, one picture or formula each | HTS non-planar coils; NCSX tolerances; no D–T; turbulence clamps T_i; ion-root impurities; bootstrap and island divertor; divertor power; size and blanket access; small database |
| 23 | Credits | |
