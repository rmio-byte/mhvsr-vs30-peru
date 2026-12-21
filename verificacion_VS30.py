"""verificacion_VS30.py — Verificación independiente de los cálculos de la V8 (Tabla S21) y
regeneración de la Figura S2 (ec. 15–16, h = 0,60). Usa solo datos publicados en el manuscrito
(Tablas S8, S9, 15 y 16) y la ficha técnica del geófono PS-4.5B (Sunfull, s. f.)."""
import numpy as np
from scipy import stats
import matplotlib; matplotlib.use('Agg'); import matplotlib.pyplot as plt

f9 = np.array([1.065041, 1.370351, 1.763183, 2.268625, 2.918960, 3.755724, 4.832358, 6.217625, 8.0])
P = np.array([[283,2.949,2.154,1.367,1.901,1.863,1.470,1.301,1.376,1.479],[308,2.954,2.120,1.380,1.574,2.491,1.861,1.176,1.130,1.583],
 [287,2.307,1.838,1.204,1.268,1.921,1.222,1.158,1.029,1.388],[301,2.628,1.852,1.323,1.524,2.755,1.305,1.104,1.159,1.268],
 [267,2.379,1.831,1.561,1.599,1.450,1.245,1.245,1.227,1.403],[300,3.256,1.993,0.978,1.181,1.513,1.716,1.605,1.024,1.162],
 [287,3.203,1.943,1.451,1.487,1.943,1.551,1.122,1.250,1.296],[311,1.707,1.549,1.185,0.979,1.353,1.903,2.257,1.940,1.222],
 [311,2.880,1.343,0.741,1.028,1.389,1.741,1.611,1.194,1.333],[264,2.616,2.461,1.705,1.725,2.141,1.328,1.415,1.502,1.570],
 [359,1.731,1.615,1.000,0.942,1.471,1.375,2.125,2.529,1.192],[294,1.814,1.824,1.255,1.255,1.373,1.804,2.186,1.294,1.324]])
C = np.array([[256,0.557,0.651,0.906,1.472,4.179,4.717,2.811,1.132,0.764],[317,0.642,0.757,1.025,2.155,3.199,3.305,3.544,2.011,1.925],
 [321,0.567,0.673,0.837,1.433,2.250,2.413,2.356,0.942,0.731],[318,0.553,0.687,0.763,1.450,2.710,2.519,1.927,0.983,1.202],
 [315,0.647,0.801,1.139,1.844,2.905,3.137,1.583,0.936,0.936],[334,0.352,0.352,0.352,0.684,1.475,2.324,2.461,2.324,1.348],
 [287,0.442,0.385,0.423,1.029,2.115,2.712,2.087,1.721,1.702],[335,0.576,0.684,0.840,1.348,2.783,4.424,4.854,2.959,2.109],
 [304,0.754,0.935,1.384,2.529,2.662,2.729,1.689,1.126,0.973],[303,0.672,0.886,1.222,2.901,3.134,2.715,1.894,1.054,1.325],
 [295,0.775,0.980,1.255,2.618,3.255,3.255,1.990,0.951,1.275],[276,0.723,0.998,1.291,2.802,2.647,2.161,1.136,0.797,1.044]])
MAM = np.array([316, 338, 317, 358, 356, 331])
R706F = {'Conservador / Ridge': 369.56, 'Conservador / RF': 380.12, 'Ampliado / Ridge': 368.46, 'Ampliado / RF': 358.18}

filas = []
def fila(concepto, valor, publicado): filas.append((concepto, valor, publicado)); print(f'{concepto:60s} {valor:>22s}   (publicado: {publicado})')

# 1. Estadísticos costeros (Tabla S1)
for n, Z in (('Pisco', P), ('Chincha', C)):
    v = Z[:, 0]
    fila(f'{n}: media; DE muestral; CV (%)', f'{v.mean():.2f}; {v.std(ddof=1):.2f}; {100*v.std(ddof=1)/v.mean():.2f}',
         '297,67; 24,81; 8,33' if n == 'Pisco' else '305,08; 23,51; 7,71')
# 2. Potencia (ec. 12) y error típico del RMSE (ec. 13)
for n, Zt, Zc, pub in (('Pisco', P, C, '24,88; 0,11'), ('Chincha', C, P, '23,70; 0,10')):
    s = Zt[:, 0].std(ddof=0); d = Zc[:, 0].mean() - Zt[:, 0].mean()
    rc = np.sqrt(s**2 + d**2); r2 = 1 - (0.9*rc/s)**2
    fila(f'{n}: RMSE_const (m/s); R²_in mínimo para −10 %', f'{rc:.2f}; {r2:.3f}', pub)
    fila(f'{n}: error típico del RMSE ≈ RMSE/√(2n) (m/s)', f'{rc/np.sqrt(24):.2f}', '≈ 5')
# 3. Forma y correlaciones (Tablas S17–S18)
fp, fc = f9[P[:, 1:].argmax(1)], f9[C[:, 1:].argmax(1)]
fila('Frecuencia mediana del máximo, Pisco / Chincha (Hz)', f'{np.median(fp):.2f} / {np.median(fc):.2f}', '1,07 / 3,76')
fila('Mann–Whitney (frecuencia del máximo), p', f'{stats.mannwhitneyu(fp, fc).pvalue:.3f}', '0,032')
rp, rc_ = P[:, 1:4].mean(1)/P[:, 4:].mean(1), C[:, 1:4].mean(1)/C[:, 4:].mean(1)
fila('Cociente H1–H3/H4–H9 mediano, Pisco / Chincha', f'{np.median(rp):.2f} / {np.median(rc_):.2f}', '1,33 / 0,39')
fila('Mann–Whitney (cociente), p', f'{stats.mannwhitneyu(rp, rc_).pvalue:.1e}', '< 0,001')
rho = [stats.spearmanr(P[:, j+1], P[:, 0]) for j in range(9)]
fila('Pisco: ρ de Spearman mínimo (2,27 Hz) y su p', f'{rho[3][0]:.3f}; {rho[3][1]:.4f}', '−0,800; 0,002')
fila('|ρ| crítico (n = 12; α = 0,05 bilateral)', f'{abs(stats.t.ppf(.975,10))/np.sqrt(10+stats.t.ppf(.975,10)**2):.3f}', '≈ 0,59')
# 4. Intervalo de predicción MAM (ec. 14) y z
m, s = MAM.mean(), MAM.std(ddof=1); h = stats.t.ppf(.975, 5)*s*np.sqrt(1+1/6)
fila('MAM: media; DE; IP 95 % (m/s)', f'{m:.2f}; {s:.2f}; {m-h:.1f}–{m+h:.1f}', '336; 18,30; 285,2–386,8')
fila('z de las cuatro estimaciones de R706F', '; '.join(f'{(v-m)/s:.2f}' for v in R706F.values()), '1,83; 2,41; 1,77; 1,21')
# 5. Sesgo del geófono (ec. 15–16)
G = lambda f, fn, h: (f/fn)**2/np.sqrt((1-(f/fn)**2)**2 + (2*h*f/fn)**2)
fb = np.array([1.40, 1.48]); g0 = G(fb, 4.5, .60)
b_fn = [100*(G(fb, fn, .60)/g0 - 1) for fn in (4.95, 4.05)]; b_h = [100*(G(fb, 4.5, h)/g0 - 1) for h in (.66, .54)]
fila('Sesgo H/V por fₙ ± 10 % en 1,40–1,48 Hz (%)', f'{min(map(min,b_fn)):.2f} a +{max(map(max,b_fn)):.2f}', '−17,65 a +23,98')
fila('Sesgo H/V por h ± 10 % en 1,40–1,48 Hz (%)', f'{min(map(min,b_h)):.2f} a +{max(map(max,b_h)):.2f}', '−1,68 a +1,59')
# 6. Coordenadas UTM de RB938 y periodo
from pyproj import Transformer
E, N = Transformer.from_crs(4326, 32718, always_xy=True).transform(-77.03912, -12.00901)
fila('RB938: UTM 18S E; N (m)', f'{E:.2f}; {N:.2f}', '277 987,53; 8 671 627,81')
fila('RB938: periodo del máximo 1/1,48 Hz (s)', f'{1/1.48:.3f}', '0,676')
# 7. Duan (Tabla S19–S20, consistencia interna)
for n, ref, pred, fd, r2b, rmse0, rmse1, pub in (('Conservador', 622.28, 573.83, 1.0474, .238, 293.29, 289.98, '−21,56; 0,255'),
                                                 ('Ampliado', 623.69, 580.44, 1.0470, .258, 257.02, 253.62, '−16,00; 0,277')):
    var = rmse0**2/(1-r2b)
    fila(f'{n}: sesgo con Duan ≈ f·pred − ref; R² con RMSE Duan', f'{fd*pred-ref:.2f}; {1-rmse1**2/var:.3f}', pub)
# 8. Número de sitios colocalizados para estimar el RMSE con precisión relativa δ (ec. 13)
for d in (.2, .1): fila(f'Sitios colocalizados para error típico relativo del RMSE ≤ {int(d*100)} %', f'{int(np.ceil(1/(2*d*d)))}', 'nuevo')

import csv
with open('tablaS21_verificacion.csv', 'w', newline='', encoding='utf-8') as fh:
    csv.writer(fh).writerows([('Concepto', 'Recalculado', 'Publicado')] + filas)

# ---- Figura S2
fr = np.logspace(np.log10(0.5), np.log10(30), 600); g0 = G(fr, 4.5, .60)
fig, ax = plt.subplots(figsize=(7, 4))
for fn, sg in ((4.05, '−10 %'), (4.95, '+10 %')):
    ax.plot(fr, 100*(G(fr, fn, .60)/g0 - 1), '-', lw=1.6, label=(r'$f_{n,H}$ = ' + f'{fn:.2f}'.replace('.', ',') + f' Hz ({sg})'))
for h, sg in ((.54, '−10 %'), (.66, '+10 %')):
    ax.plot(fr, 100*(G(fr, 4.5, h)/g0 - 1), '--', lw=1.3, label=(r'$h_H$ = ' + f'{h:.2f}'.replace('.', ',') + f' ({sg})'))
ax.axvspan(1.40, 1.48, color='0.8', zorder=0, label='Máximos de R706F y RB938')
ax.axhline(0, color='k', lw=.6); ax.set_xscale('log')
ax.set_xlabel('Frecuencia (Hz)'); ax.set_ylabel('Sesgo relativo de H/V (%)')
ax.set_xticks([0.5, 1, 2, 4.5, 10, 30]); ax.set_xticklabels(['0,5', '1', '2', '4,5', '10', '30'])
ax.legend(fontsize=7.5, frameon=False); ax.grid(alpha=.3, which='both', lw=.4)
fig.tight_layout(); fig.savefig('FigS2_sesgo_geofono.png', dpi=300)
print('Figura S2 y Tabla S21 generadas')
