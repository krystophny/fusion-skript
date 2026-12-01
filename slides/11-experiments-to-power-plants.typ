#import "theme.typ": *
#show: deck.with(chapter: 11)

// Lecture 8 (2026-12-01): catalogue questions on the tokamak operating space, D-T
// experiments and scaling to a power plant, stellarators against tokamaks.
// Pages carry figures, formulas and names only; no titles except the problem pages.
#let r(name, f) = ([#text(fill: muted, name)], f)
// Row revealed from build step k on.
#let rk(k, name, f) = (reveal(k, text(fill: muted, name)), reveal(k, f))
#let steps(..items, gap: 8mm) = grid(columns: (auto, 1fr), column-gutter: 7mm, row-gutter: gap,
  align: (right + horizon, left + horizon), ..items.pos().flatten())
#let cite-line(body) = text(size: 12pt, body)
#let note(body) = text(size: 14pt, fill: muted, body)
#let pro = rgb("#1B7F5B")
#let con = plot-orange
#let adv(k, body) = reveal(k, text(fill: pro)[#sym.plus #h(2mm) #body])
#let dis(k, body) = reveal(k, text(fill: con)[#sym.minus #h(2mm) #body])
// Problem page: one statement as title, one picture, one credit line.
#let problem(title, body, credit: none) = slide(title: title)[
  #body
  #if credit != none { place(bottom + left, dy: 9mm, text(size: 11pt, fill: muted, credit)) }
]
#let photo(file, key, height: 140mm) = [#align(center, image("/slides/photos/power-plants/" + file, height: height)) #metadata(file) #label(key)]

// --------------------------------------------------------- 11.1 Operating space
#build(4, slide(section: "operating-space", title: [Hugill diagram], heading: false)[
  #at(1, 6, y: 0mm, fig-steps("hugill", 4, columns: 6))
  #at(7, 6, y: 6mm, steps(gap: 9mm,
    r([Hugill diagram], [$1\/q_* "vs" macron(n) R \/ B$]),
    r([safety factor], $q_* = (pi a^2 B (1 + kappa^2))/(mu_0 R I_p)$),
    r([Kruskal–Shafranov], $q_* > 2$),
    rk(2, [Greenwald], $macron(n) < n_G = I_p/(pi a^2)$),
    rk(3, [runaways], [$E_phi > E_c prop n$ #h(2mm) #text(fill: muted)[low $n$]]),
  ))
])

#widget-page("operating", section: "operating-space", title: [Operating space in plasma current and density], heading: false)

#widget-page("disruption", section: "operating-space", title: [Operating point and disruption], heading: false)

// ------------------------------------------- 11.2 Tritium experiments and scaling
#slide(section: "dt-scaling", title: [D–T experiments], heading: false)[
  #at(1, 8, y: 0mm, deck-fig("dt_records", columns: 8))
  #at(9, 4, y: 8mm, steps(gap: 9mm,
    r([], $E_"fus" = integral P_"fus" dif t$),
    r([], $Q = P_"fus" \/ P_"heat"$),
    r([TFTR], [1994: 10.7 MW]),
    r([JET], [1997: 16.1 MW]),
    r([], [2023: 69 MJ]),
    r([ITER], [D–T 2039]),
  ))
  #at(1, 12, y: 150mm, cite-line[EUROfusion (2021, 2024) · ITER baseline 2024 · Creely et al., J. Plasma Phys. 86, 865860502 (2020)])
]

#build(3, slide(section: "dt-scaling", title: [Confinement scalings], heading: false)[
  #at(1, 12, y: 0mm, steps(gap: 10mm,
    r([IPB98(y,2)], $tau_E = 0.0562 thin I_p^0.93 B^0.15 macron(n)_19^0.41 P^(-0.69) R^1.97 epsilon^0.58 kappa^0.78 M^0.19$),
    rk(2, [ISS04], $tau_E = 0.134 thin a^2.28 R^0.64 P^(-0.61) macron(n)_19^0.54 B^0.84 iota_(2\/3)^0.41$),
    rk(3, [Lawson], $n k_B T tau_E >= 4.4 "bar s" quad (k_B T approx 14 "keV")$),
  ))
  #at(1, 12, y: 108mm, note[$tau_E$ in s, $I_p$ in MA, $B$ in T, $macron(n)_19$ line-averaged density in $10^19 "m"^(-3)$, $P$ loss power in MW, $R$, $a$ in m, $epsilon = a\/R$, $kappa$ elongation, $M$ ion mass in u, $iota_(2\/3)$ rotational transform at $2\/3$ radius])
  #at(1, 12, y: 150mm, cite-line[
    #link("https://doi.org/10.1088/0029-5515/39/12/302")[ITER Physics Basis, Nucl. Fusion 39, 2175 (1999)] ·
    #link("https://doi.org/10.1088/0029-5515/45/12/024")[Yamada et al., Nucl. Fusion 45, 1684 (2005)]])
])

#build(4, slide(section: "dt-scaling", title: [Consequences of the scalings], heading: false)[
  #at(1, 12, y: 0mm, steps(gap: 9mm,
    r([loss power], $P = W \/ tau_E, quad W = 3 n k_B T V$),
    rk(2, [tokamak], $tau_E prop I_p^3.0 B^0.48 n^(-0.90) T^(-2.2) R^(-0.32)$),
    rk(3, [dimensionless], $Omega_i tau_E prop rho_*^(-2.69) beta^(-0.90) nu_*^(-0.01) q^(-2.99)$),
    rk(4, [fixed $q$, $n\/n_G$, $T$], $n k_B T tau_E prop R^2.58 B^3.58, quad P_"fus" prop R B^2$),
    rk(4, [stellarator, $n prop B$], $n k_B T tau_E prop R^2.79 B^2.97, quad P_"fus" prop R^3 B^2$),
  ))
  #at(2, 10, y: 96mm, reveal(4, result-box($R prop B^(-1.39)$, [same gain, tokamak: #h(1mm) twice $B$, $0.38 times$ the size])))
  #at(1, 12, y: 152mm, note[$rho_* = rho_i \/ a$, $nu_*$ collisionality, $Omega_i = e B \/ m_i$; #h(1mm) fixed $epsilon$, $kappa$, $M$])
])

#slide(section: "dt-scaling", title: [Triple product against year], heading: false)[
  #at(1, 12, y: 0mm, deck-fig("triple_year", columns: 11))
  #at(1, 12, y: 156mm, cite-line[#link("https://doi.org/10.1063/5.0083990")[Wurzel and Hsu, Phys. Plasmas 29, 062103 (2022)], peak values, CC BY 4.0])
]

#widget-page("sizing", section: "dt-scaling", title: [Machine size and field from confinement scaling], heading: false)

#widget-page("popcon", section: "dt-scaling", title: [Operating space of a D–T device], heading: false)

// ------------------------------------------------- 11.3 Stellarators and tokamaks
#build(7, slide(section: "stellarators", title: [Stellarator against tokamak], heading: false)[
  #at(1, 6, y: 0mm)[
    #set par(leading: 0.7em)
    #text(fill: muted)[stellarator] #v(5mm)
    #adv(1)[no plasma current: no disruption]
    #v(7mm, weak: true)
    #adv(1)[no current-driven kink, no ELMs so far]
    #v(7mm, weak: true)
    #adv(2)[steady state, no current drive]
    #v(7mm, weak: true)
    #adv(3)[soft density limit: $n_c prop sqrt(P B)$]
    #v(7mm, weak: true)
    #adv(4)[no position control, low recirculating power]
    #v(7mm, weak: true)
    #adv(4)[coils fix the equilibrium]
  ]
  #at(7, 6, y: 0mm)[
    #set par(leading: 0.7em)
    #text(fill: muted)[] #v(5mm)
    #dis(5)[non-planar 3D coils, mm tolerances]
    #v(7mm, weak: true)
    #dis(5)[orbits confined only after optimisation]
    #v(7mm, weak: true)
    #dis(6)[larger aspect ratio: larger machine]
    #v(7mm, weak: true)
    #dis(6)[3D divertor, crowded blanket space]
    #v(7mm, weak: true)
    #dis(7)[β limit too, sawtooth-like crashes with ECCD]
    #v(7mm, weak: true)
    #dis(7)[small database, never D–T]
  ]
])

#slide(section: "stellarators", title: [Shown by optimisation], heading: false)[
  #at(1, 12, y: 0mm, steps(gap: 7mm,
    r([neoclassical], [W7-X: optimised transport confirmed #h(2mm) #text(fill: muted)[Beidler et al., Nature 2021]]),
    r([symmetry], [HSX: quasi-helical symmetry, no hollow density]),
    r([energy], [W7-X 2023: 1.3 GJ in 480 s; #h(1mm) 2025: 1.8 GJ in 360 s]),
    r([triple product], [W7-X 2025: tokamak level for 43–60 s, pellets]),
    r([β], [LHD: $chevron.l beta chevron.r = 5.1 %$; #h(1mm) W7-X: 3 %]),
    r([exhaust], [island divertor detached: $< 0.5 "MW/m"^2$ for 30 s]),
    r([pulse length], [LHD: 48 min (2 keV) #h(2mm) #text(fill: muted)[LHD closed 2025]]),
  ))
  #at(1, 12, y: 150mm, cite-line[
    #link("https://doi.org/10.1038/s41586-021-03687-w")[Beidler et al., Nature 596, 221 (2021)] ·
    #link("https://doi.org/10.1103/PhysRevLett.98.085002")[Canik et al., PRL 98, 085002 (2007)] ·
    #link("https://doi.org/10.1088/1741-4326/abb51e")[Schmitz et al., NF 61, 016026 (2021)] · IPP 2023, 2025])
]

#slide(section: "stellarators", title: [Coming years], heading: false)[
  #at(1, 12, y: 0mm, steps(gap: 7mm,
    r([2026–27], [W7-X OP2.4, OP2.5: 6 GJ, pulses $> 500$ s, fast ions with ICRH and NBI]),
    r([2027], [first large non-planar HTS model coil (Proxima)]),
    r([2029], [Infinity One start (Type One Energy)]),
    r([early 2030s], [Alpha (Proxima), Helical Fusion, Renaissance, Thea Eos]),
    r([2030s], [Stellaris, Infinity Two: 800 MW fusion]),
    r([goal], [W7-X: 18 GJ, 30 min #h(3mm) Germany: first fusion plant 2040]),
  ))
  #at(1, 12, y: 150mm, cite-line[announced plans · #link("https://doi.org/10.1016/j.fusengdes.2025.114868")[Lion et al., Fusion Eng. Des. (2025)] · IPP W7-X proposals · Type One Energy, J. Plasma Phys. (2025)])
]

#problem([Non-planar coils are hard to wind with HTS tape], credit: [NCSX modular coil filament, STELLOPT benchmark; ribbon width exaggerated])[
  #at(1, 12, y: -4mm, deck-fig("hts_coil", columns: 12))
  #at(1, 12, y: 134mm, align(center)[$epsilon_"hard" = w \/ (2 r) lt.tilde 0.2 – 0.4 %$ #h(8mm) #text(fill: muted)[$w approx 4 "mm"$ tape width]])
]

#problem([Coil tolerances ended NCSX], credit: [NCSX coil winding, U.S. Department of Energy, public domain])[
  #at(1, 7, y: 0mm, photo("ncsx-coil-fabrication.jpg", "photo-ncsx", height: 140mm))
  #at(8, 5, y: 20mm, steps(gap: 9mm,
    r([tolerance], [0.5 mm]),
    r([cost], [\$102 M → \$170 M]),
    r([cancelled], [2008, 80 % built]),
  ))
]

#problem([No stellarator has burned D–T or confined fusion alphas], credit: [LHD vessel, Justin Ruckman, CC BY 2.0])[
  #at(1, 12, y: 0mm, photo("lhd-interior.jpg", "photo-lhd", height: 138mm))
]

#problem([Turbulence clamps the ion temperature])[
  #at(2, 10, y: 20mm, steps(gap: 14mm,
    r([W7-X, ECRH], text(size: result-size)[$T_i (0) = 1.5 plus.minus 0.2 "keV"$]),
    r([after pellets], text(size: result-size)[$T_i > 3 "keV"$]),
    r([needed], text(size: result-size)[$T_i approx 10–20 "keV"$]),
  ))
  #at(1, 12, y: 146mm, cite-line[
    #link("https://doi.org/10.1088/1741-4326/ac1653")[Beurskens et al., NF 61, 116072 (2021)] ·
    #link("https://doi.org/10.1088/1741-4326/ab7867")[Bozhenkov et al., NF 60, 066011 (2020)]])
]

#problem([Ion root pulls impurities into the core])[
  #at(2, 10, y: 24mm, steps(gap: 14mm,
    r([ion root], text(size: result-size)[$E_r < 0$]),
    r([impurity], text(size: result-size)[$v_Z prop Z e E_r \/ T_Z < 0$]),
    r([tokamak], [no neoclassical $E_r$ drive: ambipolar by symmetry]),
  ))
  #at(1, 12, y: 146mm, cite-line[#link("https://doi.org/10.1088/0034-4885/77/8/087001")[Helander, Rep. Prog. Phys. 77, 087001 (2014)]])
]

#problem([Bootstrap current moves the island divertor])[
  #at(2, 10, y: 24mm, steps(gap: 14mm,
    r([transform], text(size: result-size)[$iota = iota_"vac" + Delta iota (I_"bs")$]),
    r([divertor], text(size: result-size)[$iota_"edge" = 5\/5$]),
    r([W7-X], [mirror ratio sets $I_"bs"$, as predicted]),
  ))
  #at(1, 12, y: 146mm, cite-line[#link("https://doi.org/10.1038/s41567-018-0141-9")[Dinklage et al., Nature Phys. 14, 855 (2018)]])
]

#problem([Island divertor is not proven at reactor power])[
  #at(2, 10, y: 24mm, steps(gap: 14mm,
    r([W7-X detached], text(size: result-size)[$5 -> 0.5 "MW/m"^2$, #h(1mm) 30 s]),
    r([targets], [10 MW/m² steady, middle part 1 MW/m²]),
    r([reactor], [$P_"sep" tilde 100 "MW"$, years of operation]),
  ))
  #at(1, 12, y: 146mm, cite-line[#link("https://doi.org/10.1088/1741-4326/abb51e")[Schmitz et al., NF 61, 016026 (2021)]])
]

#problem([Reactors come out large, coils crowd the blanket], credit: [W7-X magnets, M. Nagel et al., CC BY 3.0])[
  #at(1, 8, y: 0mm, photo("w7x-magnet-system.jpg", "photo-w7x", height: 120mm))
  #at(9, 4, y: 20mm, steps(gap: 9mm,
    r([HELIAS 5-B], [$R = 22$ m]),
    r([ITER], [$R = 6.2$ m]),
    r([coil–plasma], [1.3 m]),
  ))
  #at(1, 12, y: 140mm, cite-line[#link("https://doi.org/10.1016/j.fusengdes.2013.01.035")[Schauer et al., Fusion Eng. Des. 88, 1619 (2013)]])
]

#problem([The stellarator database is small])[
  #at(2, 10, y: 24mm, steps(gap: 14mm,
    r([ISS04], text(size: result-size)[3300 discharges, 9 devices]),
    r([renormalisation], text(size: result-size)[$tau_E = f_"ren" tau_"ISS04"$]),
    r([tokamaks], [IPB98(y,2) → ITER, SPARC designs]),
  ))
  #at(1, 12, y: 146mm, cite-line[#link("https://doi.org/10.1088/0029-5515/45/12/024")[Yamada et al., Nucl. Fusion 45, 1684 (2005)]])
]

#credits-page((
  ("photo-ncsx", [NCSX coil winding, U.S. Department of Energy, public domain], "commons.wikimedia.org/wiki/File:NCSX_coil-fabrication.jpg"),
  ("photo-lhd", [Large Helical Device vessel, Justin Ruckman, CC BY 2.0], "commons.wikimedia.org/wiki/File:Large_Helical_Device_mirrored_(2725741289).jpg"),
  ("photo-w7x", [Wendelstein 7-X magnet system, M. Nagel, C. P. Dhard, H. Bau, H.-S. Bosch, U. Meyer, S. Raatz, K. Risse, T. Rummel, CC BY 3.0], "commons.wikimedia.org/wiki/File:Wendelstein_7-X_schematic_view_of_magnets_system.jpg"),
), [Data: Wurzel and Hsu 2022, ITER Physics Basis 1999, Yamada et al. 2005, Martin et al. 2008, Ryter et al. 2014, STELLOPT NCSX benchmark. Drawings, plots, widgets, calculations: Christopher Albert, CC BY 4.0.])
