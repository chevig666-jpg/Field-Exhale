"""CMB-канал: перенос плотности ТМ на рекомбинацию, по узлам солвера.

Формула из журнала (2а / 2c-3.2.3, проверена двумя независимыми путями):

    drho_c / rho_c  =  exp(dc * (phi_rec - phi_0)/M_Pl) - 1

Здесь (phi_rec - phi_0)/M_Pl = u(a_rec) - u(1), где u = phi/M_Pl -- та самая
переменная, что стоит в потенциале m^2 u^2 / 6 в солвере. Отдельного
интегрирования не нужно: солвер уже держит u(a).

Смысл проверки: Planck знает omega_c = Omega_c h^2 с точностью ~1%, а модель
предсказывает, что на рекомбинации плотность ТМ отличается от экстраполяции
a^-3 на величину eps. Если eps >> 1%, канал мертв -- и это видно без всякого
Boltzmann-кода.

Оговорка (честная): eps -- размер эффекта, а не строгое исключение. Точное
исключение требует переноса eps на тройку (R, l_A, omega_b) и refit. Но если
eps в разы больше точности Planck, а свободных параметров, чтобы его поглотить,
нет, вывод устойчив.

    python cmb_transfer.py 0.9 0,0.03,0.06,0.1 B
"""
import json
import math
import sys

import os
DIR = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, DIR)
import solver as S

A_REC = 1.0 / 1101.0          # z_rec ~ 1100

# Planck 2018 (TT,TE,EE+lowE+lensing)
OMEGA_C_H2 = 0.1200
SIGMA_OMEGA_C_H2 = 0.0012     # 1,0%


def delta_u(r):
    """(phi_rec - phi_0)/M_Pl для узла солвера."""
    u_rec, _, _ = S.state_at(r["_sol"], A_REC)
    u_0, _, _ = S.state_at(r["_sol"], 1.0)
    return u_rec - u_0


def main():
    masses = [float(x) for x in sys.argv[1].split(",")] if len(sys.argv) > 1 \
        else [0.9]
    dcs = [float(x) for x in sys.argv[2].split(",")] if len(sys.argv) > 2 \
        else [0.0, 0.03, 0.06, 0.1]
    branches = sys.argv[3].split(",") if len(sys.argv) > 3 else ["B"]

    print(f"рекомбинация: z = 1101 (a = {A_REC:.2e})")
    print(f"Planck: omega_c h^2 = {OMEGA_C_H2} +- {SIGMA_OMEGA_C_H2} "
          f"({100*SIGMA_OMEGA_C_H2/OMEGA_C_H2:.1f}%)")
    print()
    print(f"  {'m':>5} {'dc':>5} {'br':>3} {'phi_rec/M':>10} {'phi_0/M':>9} "
          f"{'du':>8} {'eps':>9} {'eps/sigma':>10}")
    print("  " + "-" * 70)

    out = []
    for m in masses:
        for dc in dcs:
            for br in (branches if dc != 0.0 else ["B"]):
                try:
                    r = S.node(m, dc, br)
                except Exception as e:
                    print(f"  {m:>5.2f} {dc:>5.2f} {br:>3}  ОШИБКА: {str(e)[:40]}")
                    continue
                du = delta_u(r)
                eps = math.exp(dc * du) - 1.0
                sig = eps / SIGMA_OMEGA_C_H2
                u_rec, _, _ = S.state_at(r["_sol"], A_REC)
                u_0, _, _ = S.state_at(r["_sol"], 1.0)
                out.append(dict(m=m, dc=dc, branch=br, du=du, eps=eps,
                                weff0=r["weff0"], R0=r["R0"]))
                print(f"  {m:>5.2f} {dc:>5.2f} {br:>3} "
                      f"{u_rec:>+10.4f} {u_0:>+9.4f} {du:>+8.4f} "
                      f"{100*eps:>+8.2f}% {sig:>+10.1f}", flush=True)

    json.dump(out, open("/tmp/opencode/run/cmb_transfer.json", "w"), indent=1)
    print("\nсохранено: /tmp/opencode/run/cmb_transfer.json")


if __name__ == "__main__":
    main()
