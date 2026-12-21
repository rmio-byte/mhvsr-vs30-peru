"""Adaptación para V8 del análisis complementario original. Valores redondeados del artículo.
Figuras 11, 13, 14 y tablas 16, S17, S18. S19 y S20 se calculan en reproducir.py.
La figura S2 corresponde exclusivamente a verificacion_VS30.py.
"""
import os, json
import numpy as np
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
from scipy import stats

os.makedirs("figuras", exist_ok=True); os.makedirs("tablas", exist_ok=True)
plt.rcParams.update({"font.family": "DejaVu Sans", "font.size": 9, "axes.spines.top": False,
                     "axes.spines.right": False, "savefig.dpi": 300})
C_P, C_C, C_G, C_A = "#1f6f8b", "#c0582f", "#6b6b6b", "#b9b9b9"
R = {}
from matplotlib.ticker import FuncFormatter, NullFormatter
COMA = FuncFormatter(lambda v, p: (f"{v:g}").replace(".", ","))

# ---------------------------------------------------------------- datos del manuscrito
F12 = np.array([0.5, 0.643332, 0.827753, 1.065041, 1.370351, 1.763183, 2.268625,
                2.918960, 3.755724, 4.832358, 6.217625, 8.0])
RNG = {  # Tabla S5: min18, max18, min59, max59
 "min18": [0.761,0.715,0.759,0.731,0.702,0.710,0.770,0.815,0.760,0.713,0.531,0.399],
 "max18": [2.615,3.030,3.080,3.399,3.556,2.746,2.214,2.194,1.827,1.777,1.718,1.696],
 "min59": [0.645,0.659,0.623,0.578,0.486,0.397,0.355,0.319,0.418,0.401,0.427,0.368],
 "max59": [2.615,3.030,3.080,3.399,3.556,3.015,2.348,2.576,3.587,2.916,1.944,2.209]}
RNG = {k: np.array(v)[3:] for k, v in RNG.items()}          # nueve frecuencias 1,065–8 Hz
F9 = F12[3:]
PISCO = np.array([  # Tabla S8: VS30, H1..H9
 [283,2.949,2.154,1.367,1.901,1.863,1.470,1.301,1.376,1.479],
 [308,2.954,2.120,1.380,1.574,2.491,1.861,1.176,1.130,1.583],
 [287,2.307,1.838,1.204,1.268,1.921,1.222,1.158,1.029,1.388],
 [301,2.628,1.852,1.323,1.524,2.755,1.305,1.104,1.159,1.268],
 [267,2.379,1.831,1.561,1.599,1.450,1.245,1.245,1.227,1.403],
 [300,3.256,1.993,0.978,1.181,1.513,1.716,1.605,1.024,1.162],
 [287,3.203,1.943,1.451,1.487,1.943,1.551,1.122,1.250,1.296],
 [311,1.707,1.549,1.185,0.979,1.353,1.903,2.257,1.940,1.222],
 [311,2.880,1.343,0.741,1.028,1.389,1.741,1.611,1.194,1.333],
 [264,2.616,2.461,1.705,1.725,2.141,1.328,1.415,1.502,1.570],
 [359,1.731,1.615,1.000,0.942,1.471,1.375,2.125,2.529,1.192],
 [294,1.814,1.824,1.255,1.255,1.373,1.804,2.186,1.294,1.324]])
CHINCHA = np.array([  # Tabla S9
 [256,0.557,0.651,0.906,1.472,4.179,4.717,2.811,1.132,0.764],
 [317,0.642,0.757,1.025,2.155,3.199,3.305,3.544,2.011,1.925],
 [321,0.567,0.673,0.837,1.433,2.250,2.413,2.356,0.942,0.731],
 [318,0.553,0.687,0.763,1.450,2.710,2.519,1.927,0.983,1.202],
 [315,0.647,0.801,1.139,1.844,2.905,3.137,1.583,0.936,0.936],
 [334,0.352,0.352,0.352,0.684,1.475,2.324,2.461,2.324,1.348],
 [287,0.442,0.385,0.423,1.029,2.115,2.712,2.087,1.721,1.702],
 [335,0.576,0.684,0.840,1.348,2.783,4.424,4.854,2.959,2.109],
 [304,0.754,0.935,1.384,2.529,2.662,2.729,1.689,1.126,0.973],
 [303,0.672,0.886,1.222,2.901,3.134,2.715,1.894,1.054,1.325],
 [295,0.775,0.980,1.255,2.618,3.255,3.255,1.990,0.951,1.275],
 [276,0.723,0.998,1.291,2.802,2.647,2.161,1.136,0.797,1.044]])
MAM = np.array([316, 338, 317, 358, 356, 331])                       # Tabla 15
R706F = {"Conservador / Ridge": (369.56, 405.35, 375.44, 38.37),      # Tablas 14 y S4
         "Conservador / RF":    (380.12, 412.62, 383.34, 5.18),
         "Ampliado / Ridge":    (368.46, 384.38, 374.96, 40.28),
         "Ampliado / RF":       (358.18, 498.65, 392.73, 26.98)}
T11 = {  # Tabla 11: n, MAE, RMSE, sesgo, MAPE
 "Conservador / constante": (18, 278.30, 357.39, 5.52, 50.43),
 "Conservador / Ridge": (18, 197.05, 293.29, -48.44, 31.13),
 "Conservador / RF": (18, 195.57, 297.20, -9.86, 32.14),
 "Ampliado / constante": (59, 242.34, 306.14, 1.59, 43.95),
 "Ampliado / Ridge": (59, 182.28, 257.02, -43.26, 27.77),
 "Ampliado / RF": (59, 185.10, 247.05, 10.97, 30.91)}

# ============================================================ A. Dominio de rango costero
rows = []
for zona, M in (("Pisco", PISCO), ("Chincha", CHINCHA)):
    H = M[:, 1:]
    for tag in ("18", "59"):
        out = (H < RNG["min" + tag]) | (H > RNG["max" + tag])
        nout = out.sum(1)
        rows.append([zona, tag, int((nout == 0).sum()), float(np.median(nout)), int(nout.max()),
                     int(out[:, :3].sum()), int(out.sum())])
R["rango_costero"] = rows
with open("tablas/TablaS17_rango_costero.csv", "w") as f:
    f.write("zona,conjunto,pares_dentro_de_rango,mediana_fuera,max_fuera,fuera_en_H1-H3,total_fuera\n")
    for r in rows: f.write(",".join(map(str, r)) + "\n")

# Forma espectral: frecuencia del máximo y cociente baja/alta frecuencia
def shape(M):
    H = M[:, 1:]
    return F9[H.argmax(1)], H[:, :3].mean(1) / H[:, 3:].mean(1)
fP, rP = shape(PISCO); fC, rC = shape(CHINCHA)
R["forma"] = {"Pisco_fmax_mediana": float(np.median(fP)), "Chincha_fmax_mediana": float(np.median(fC)),
              "Pisco_cociente_baja_alta": float(np.median(rP)), "Chincha_cociente_baja_alta": float(np.median(rC)),
              "MannWhitney_p_fmax": float(stats.mannwhitneyu(fP, fC).pvalue),
              "MannWhitney_p_cociente": float(stats.mannwhitneyu(rP, rC).pvalue)}

# ---------------------------------------------------------------- Figura 13
fig, axs = plt.subplots(1, 2, figsize=(7.2, 3.0), sharey=True)
for ax, zona, M, c in ((axs[0], "Pisco", PISCO, C_P), (axs[1], "Chincha", CHINCHA, C_C)):
    ax.fill_between(F9, RNG["min59"], RNG["max59"], color=C_A, alpha=.45, lw=0, label="Rango USGS ampliado (59)")
    ax.fill_between(F9, RNG["min18"], RNG["max18"], color=C_G, alpha=.45, lw=0, label="Rango USGS conservador (18)")
    for h in M[:, 1:]: ax.plot(F9, h, color=c, lw=.7, alpha=.55)
    ax.plot(F9, np.median(M[:, 1:], 0), color=c, lw=2, label=f"{zona}: mediana (n = 12)")
    ax.set_xscale("log"); ax.set_yscale("log"); ax.set_xlabel("Frecuencia (Hz)")
    ax.set_xticks([1, 2, 4, 8]); ax.set_xticklabels(["1", "2", "4", "8"]); ax.xaxis.set_minor_formatter(NullFormatter())
    ax.set_yticks([0.3, 0.5, 1, 2, 3, 5]); ax.yaxis.set_major_formatter(COMA); ax.yaxis.set_minor_formatter(NullFormatter())
    ax.set_title(f"({'a' if zona=='Pisco' else 'b'}) {zona}", loc="left", fontsize=9)
axs[0].set_ylabel("Amplitud H/V")
h1, l1 = axs[0].get_legend_handles_labels(); h2, l2 = axs[1].get_legend_handles_labels()
fig.legend(h1 + h2[2:], l1 + l2[2:], fontsize=7, frameon=False, ncol=4, loc="lower center")
fig.tight_layout(rect=(0, 0.08, 1, 1)); fig.savefig("figuras/Figura13_curvas_costeras_dominio.png"); plt.close(fig)

# ============================================================ B. Potencia de la prueba costera
# Correlaciones de Spearman por frecuencia (dentro de zona y conjunto)
corr = []
for zona, M in (("Pisco", PISCO), ("Chincha", CHINCHA), ("Conjunto", np.vstack([PISCO, CHINCHA]))):
    for j in range(9):
        rho, p = stats.spearmanr(M[:, j + 1], M[:, 0])
        corr.append([zona, F9[j], rho, p])
with open("tablas/TablaS18_correlaciones.csv", "w") as f:
    f.write("zona,frecuencia_Hz,rho_Spearman,p\n")
    for r in corr: f.write(f"{r[0]},{r[1]:.3f},{r[2]:.3f},{r[3]:.3f}\n")
R["corr_max_abs"] = {z: max(abs(r[2]) for r in corr if r[0] == z) for z in ("Pisco", "Chincha", "Conjunto")}

# R² de validación cruzada dejando uno fuera (LOO) dentro de cada zona: mejor predictor lineal de una sola amplitud
def loo_r2_best(M):
    y = M[:, 0]; best = (-np.inf, None)
    for j in range(9):
        x = np.log(M[:, j + 1]); pred = np.empty_like(y, dtype=float)
        for i in range(len(y)):
            m = np.ones(len(y), bool); m[i] = False
            b = np.polyfit(x[m], np.log(y[m]), 1); pred[i] = np.exp(np.polyval(b, x[i]))
        r2 = 1 - np.sum((y - pred) ** 2) / np.sum((y - y.mean()) ** 2)
        if r2 > best[0]: best = (r2, F9[j])
    return best
R["LOO_R2_mejor_amplitud"] = {"Pisco": loo_r2_best(PISCO), "Chincha": loo_r2_best(CHINCHA)}

# RMSE de la constante cruzada y R² dentro de zona necesario para reducirla
def const_rmse(test, cal):
    return float(np.sqrt(np.mean((test[:, 0] - cal[:, 0].mean()) ** 2)))
rc = {"Pisco": const_rmse(PISCO, CHINCHA), "Chincha": const_rmse(CHINCHA, PISCO)}
R["RMSE_constante"] = rc
sd = {"Pisco": PISCO[:, 0].std(ddof=0), "Chincha": CHINCHA[:, 0].std(ddof=0)}
# Un modelo calibrado sin sesgo con R²_in dentro de zona tiene RMSE ≈ σ·sqrt(1-R²_in).
R2_needed = {z: 1 - (0.9 * rc[z] / sd[z]) ** 2 for z in rc}   # para mejorar un 10 %
R["R2_necesario_mejora10"] = R2_needed
# Error típico del RMSE con n = 12 (aprox. normal): RMSE/sqrt(2n)
R["SE_RMSE_n12"] = {z: rc[z] / np.sqrt(24) for z in rc}

# ---------------------------------------------------------------- Figura 14
fig, axs = plt.subplots(1, 2, figsize=(7.2, 2.9))
r2 = np.linspace(0, 0.8, 200)
for z, c in (("Pisco", C_P), ("Chincha", C_C)):
    axs[0].plot(r2, sd[z] * np.sqrt(1 - r2), color=c, lw=1.8, label=f"{z}: modelo calibrado sin sesgo")
    axs[0].axhline(rc[z], color=c, ls=":", lw=1.2)
    axs[0].text(0.02, rc[z] + (0.5 if z == "Pisco" else -1.3), f"constante cruzada, {z} ({rc[z]:.1f} m/s)".replace(".", ","), color=c, fontsize=7)
axs[0].set_xlabel("R² dentro de la zona"); axs[0].set_ylabel("RMSE (m/s)")
axs[0].set_title("(a) Cota del RMSE alcanzable", loc="left", fontsize=9); axs[0].legend(fontsize=7, frameon=False, loc="lower left")
axs[0].set_ylim(10, 30); axs[0].xaxis.set_major_formatter(COMA)
for k, (z, c, dx) in enumerate((("Pisco", C_P, -0.13), ("Chincha", C_C, 0.13))):
    rr = [r[2] for r in corr if r[0] == z]
    axs[1].bar(np.arange(9) + dx, rr, width=0.26, color=c, label=z)
crit = 0.587  # |ρ| crítico de Spearman, n = 12, α = 0,05 bilateral
axs[1].axhline(crit, color="k", lw=.8, ls="--"); axs[1].axhline(-crit, color="k", lw=.8, ls="--")
axs[1].set_xticks(range(9)); axs[1].set_xticklabels([f"{v:.2g}".replace(".", ",") for v in F9], rotation=45, fontsize=7)
axs[1].yaxis.set_major_formatter(COMA); axs[1].text(8.4, -crit - 0.1, "|ρ| crítico (α = 0,05)", fontsize=6.5, ha="right")
axs[1].set_xlabel("Frecuencia (Hz)"); axs[1].set_ylabel("ρ de Spearman (H/V, VS30)")
axs[1].set_title("(b) Correlación por frecuencia", loc="left", fontsize=9); axs[1].legend(fontsize=7, frameon=False)
fig.tight_layout(); fig.savefig("figuras/Figura14_potencia_prueba_costera.png"); plt.close(fig)

# ============================================================ C. R706F frente a referencias MAM
mu, s = MAM.mean(), MAM.std(ddof=1)
t975 = stats.t.ppf(0.975, len(MAM) - 1)
pi = (mu - t975 * s * np.sqrt(1 + 1 / len(MAM)), mu + t975 * s * np.sqrt(1 + 1 / len(MAM)))
R["MAM"] = {"media": mu, "DE": s, "IP95": pi}
tab = []
for k, (c12, c9, mrec, sdrec) in R706F.items():
    tab.append([k, c12, (c12 - mu) / s, c12 - MAM.max(), pi[0] <= c12 <= pi[1], c9, 100 * (c9 / c12 - 1), sdrec / mrec * 100])
R["R706F"] = tab
with open("tablas/Tabla16_R706F_vs_MAM.csv", "w") as f:
    f.write("modelo,VS30_12,z_MAM,dif_max_MAM,dentro_IP95,VS30_9,cambio_12a9_pct,CV_registros_pct\n")
    for r in tab: f.write(",".join(f"{v:.2f}" if isinstance(v, float) else str(v) for v in r) + "\n")

fig, ax = plt.subplots(figsize=(7.2, 3.0))
ax.axhspan(pi[0], pi[1], color=C_A, alpha=.35, lw=0, label="Intervalo de predicción 95 % de las referencias MAM")
ax.axhspan(MAM.min(), MAM.max(), color=C_G, alpha=.35, lw=0, label="Rango MAM (316–358 m/s)")
ax.axhline(mu, color="k", lw=.8, ls="--", label=f"Media MAM ({mu:.0f} m/s)")
x = np.arange(len(R706F))
for i, (k, (c12, c9, mrec, sdrec)) in enumerate(R706F.items()):
    ax.errorbar(i - .12, mrec, yerr=sdrec, fmt="o", color=C_P, ms=4, capsize=3, label="Media ± DE de 10 registros" if i == 0 else None)
    ax.plot(i, c12, "D", color="k", ms=5, label="Curva promedio, 12 amplitudes" if i == 0 else None)
    ax.plot(i + .12, c9, "s", color=C_C, ms=5, label="Curva promedio, 9 amplitudes" if i == 0 else None)
ax.set_xticks(x); ax.set_xticklabels(list(R706F)); ax.set_ylabel("VS30 (m/s)")
ax.set_xlim(-.5, 3.5); ax.legend(fontsize=6.5, frameon=False, ncol=2, loc="upper left"); ax.set_ylim(270, 560)
fig.tight_layout(); fig.savefig("figuras/Figura11_R706F_vs_MAM.png"); plt.close(fig)

json.dump(R, open("tablas/resultados.json", "w"), indent=1, default=lambda o: o.tolist() if hasattr(o, "tolist") else str(o))
