"""
X2-МАШИНА DESI DR2 (2c-3.3.1). Восстановлена 01.12.2026. НЕ УДАЛЯТЬ.
Данные: 13 компонент = BGS D_V + 6 бинов x (D_M, D_H), блочно-диагональная
ковариация с корреляцией r_{M,H} на бин (CORR_MH; пока предварительные).
Источники: DESI DR2 (arXiv:2503.14738), таблица воспроизведена в arXiv:2506.17926.
КРИТИЧНО: D_V = (z * D_M^2 * D_H)^(1/3) — z в ПЕРВОЙ степени.
  (Баг z^2 в первой версии давал chi2=1843 и был выловлен 01.12.2026.)
Параметры: (Om, Hrd), где Hrd = H0*rd [км/с]. Модель: плоский LCDM.
Контроли 01.12.2026 (все PASS, но на ПРЕДВАРИТЕЛЬНОЙ ковариации -- см. ниже):
  1. LCDM best-fit:   Om=0.3012, chi2_block=17.56, chi2_diag=11.42
     (эталон по протоколу: Om=0.3013, 17.74 / 10.5)
  2. Синтетика: без шума chi2=0.0000; с шумом Om=0.3004, chi2=9.95 (~11) PASS
  3. No-Lya:          Om=0.3026, dchi2=-0.09 (эталон 0.3029, -0.10) PASS
  4. Вектор arXiv:    Om=0.3013, chi2=17.73; макс. расх. компонент 0.04 сигма PASS
  5. Нормировка: Om=0.2943 фикс -> Hrd=10167 -> H0=69.12 (эталон 10166/69.1) PASS

ИСПРАВЛЕНО 02.12.2026: данные и ковариация заменены на ОФИЦИАЛЬНЫЕ
(CobayaSampler/bao_data/desi_bao_dr2). Главное: r_{M,H} была с перевёрнутым
знаком (+0.46 вместо -0.45), это завышало chi2 на 7 единиц. Контроли 1,3,4,5
выше получены на старой ковариации и БОЛЬШЕ НЕ ЭТАЛОНЫ.

Новый эталон (официальные файлы, 13 точек, dof=11):
  Om=0.2975, Hrd=10154 км/с, chi2=10.27, chi2/dof=0.934, худший pull -1.97
  (совпадает с опубликованным DESI DR2 BAO-only LCDM)
Проверка: desi_dr2_check.py печатает то же самое независимым кодом.
"""
import numpy as np
from scipy.optimize import minimize
from scipy.integrate import quad

C_KMS = 299792.458

# ---------- Данные DESI DR2: 13 компонент ----------
# Порядок: BGS D_V; затем по бинам (D_M, D_H)
# Значения и сигмы -- из официального файла (CobayaSampler/bao_data/desi_bao_dr2,
# desi_gaussian_bao_ALL_GCcomb_{mean,cov}.txt), 02.12.2026.
# ВНИМАНИЕ: в официальном файле Lyalpha идёт (D_H, D_M), здесь -- (D_M, D_H);
# поэтому Lya_DM=38.989 (sigma 0.532), Lya_DH=8.632 (sigma 0.101).
Z_BIN   = [0.295, 0.510, 0.706, 0.934, 1.321, 1.484, 2.330]
DATA    = [7.94167639,
           13.58758434, 21.86294686,
           17.35069094, 19.45534918,
           21.57563956, 17.64149464,
           27.60085612, 14.17602155,
           30.51190063, 12.81699964,
           38.98897396,  8.63154567]
ERR     = [0.07609196,
           0.16836678, 0.42886832,
           0.17993122, 0.33387003,
           0.16178159, 0.20104325,
           0.32455588, 0.22455135,
           0.76355764, 0.51801177,
           0.53168203, 0.10106245]
# r_{M,H} ОТРИЦАТЕЛЬНАЯ: при фиксированном D_V оценки D_M и D_H антикоррелированы.
# Знак был перевёрнут (+0.459...) -- это стоило 7 единиц chi2 (17.56 вместо 10.27).
CORR_MH = [-0.451565, -0.395258, -0.347233, -0.398341, -0.493552, -0.430638]
NAMES   = ["BGS_DV","LRG1_DM","LRG1_DH","LRG2_DM","LRG2_DH",
           "LRG3ELG1_DM","LRG3ELG1_DH","ELG2_DM","ELG2_DH",
           "QSO_DM","QSO_DH","Lya_DM","Lya_DH"]

# Блочно-диагональная ковариация: 1x1 (BGS) + 2x2 с корреляцией r_MH на бин
COV = np.zeros((13, 13))
COV[0, 0] = ERR[0]**2
for b in range(6):
    i, j = 1 + 2*b, 2 + 2*b
    r = CORR_MH[b]
    COV[i, i] = ERR[i]**2
    COV[j, j] = ERR[j]**2
    COV[i, j] = COV[j, i] = r * ERR[i] * ERR[j]
COV_INV = np.linalg.inv(COV)

# Диагональная ковариация (для контроля 4 и сравнения)
DIAG_INV = np.diag(1.0/np.array(ERR)**2)
DATA = np.array(DATA)

# ---------- Модель: плоский LCDM ----------
def E2(z, Om):
    return Om*(1.0+z)**3 + (1.0-Om)

def DM_rd(z, Om, Hrd):
    """D_M/rd = (c/Hrd) * int dz'/E(z')"""
    I = quad(lambda zz: 1.0/np.sqrt(E2(zz, Om)), 0.0, z, limit=200)[0]
    return (C_KMS/Hrd) * I

def DH_rd(z, Om, Hrd):
    """D_H/rd = (c/Hrd) / E(z)"""
    return (C_KMS/Hrd) / np.sqrt(E2(z, Om))

def model_vec(Om, Hrd):
    v = np.empty(13)
    DM1, DH1 = DM_rd(Z_BIN[0], Om, Hrd), DH_rd(Z_BIN[0], Om, Hrd)
    v[0] = (Z_BIN[0]*DM1**2*DH1)**(1.0/3.0)     # D_V для BGS: z в ПЕРВОЙ степени!
    for b in range(6):
        v[1+2*b] = DM_rd(Z_BIN[1+b], Om, Hrd)
        v[2+2*b] = DH_rd(Z_BIN[1+b], Om, Hrd)
    return v

def chi2_m(Om, Hrd, inv=COV_INV, y=DATA, mask=None):
    v = model_vec(Om, Hrd)
    if mask is not None:
        v = v[mask]
    d = y - v
    return float(d @ inv @ d)

def best_fit(inv=COV_INV, y=DATA, mask=None, x0=(0.30, 10166.0)):
    res = minimize(lambda p: chi2_m(p[0], p[1], inv, y, mask), x0,
                   method="Nelder-Mead",
                   options=dict(xatol=1e-8, fatol=1e-10, maxiter=4000))
    return res.x, float(res.fun)

# ---------- Контроли (запускать интерактивно; эталоны в докстринге) ----------
if __name__ == "__main__":
    x1, c1 = best_fit()
    print("K1 LCDM:     Om=%.4f Hrd=%.2f chi2_block=%.2f chi2_diag=%.2f" % (
        x1[0], x1[1], c1, chi2_m(x1[0], x1[1], DIAG_INV)))
    mask = np.r_[np.ones(11, bool), np.zeros(2, bool)].astype(bool)
    x4, c4 = best_fit(np.linalg.inv(COV[np.ix_(mask, mask)]), DATA[mask], mask=mask)
    print("K3 no-Lya:   Om=%.4f chi2=%.2f dchi2=%.2f" % (x4[0], c4, c4-c1))
    res_h = minimize(lambda p: chi2_m(0.2943, p[0]), (10166.0,), method="Nelder-Mead")
    print("K5 бонус:    Hrd=%.1f -> H0=%.2f" % (res_h.x[0], res_h.x[0]/147.1))
