# Первоисточники

Снимки внешних источников, к которым обращались при разборе шага 0
(нормировка `T_source`, `Weyl`, `delta_p_l_k`, интеграл Бесселя).
Скачано 2026-12-05.

## CAMB

Репозиторий: https://github.com/cmbant/CAMB
Ветка: `master`, коммит дерева: `033b501d61bb18376c34f7c98cdd1c51b8a2885d`
(проверено по GitHub API 05.12.2026, дата коммита 03.12.2026).
Локально установлен `camb==2.0.5`, тег `2.0.5` —
`1d1d3d6d09e499291651855d4d8286419030a32b`; численные проверки
(`BessIntBoost`, `T_source`, `delta_p_l_k`) выполнены именно на
установленной 2.0.5, снимок `master` — для чтения алгоритма.

| Файл | Ссылка | Зачем |
|---|---|---|
| `camb/fortran/cmbmain.f90` | https://raw.githubusercontent.com/cmbant/CAMB/master/fortran/cmbmain.f90 | `DoSourceIntegration`, `DoFlatIntegration`, `CalcScalCls`: собственно интеграл источников по Бесселю, обрезка хвоста и `BessIntBoost` |
| `camb/fortran/equations.f90` | https://raw.githubusercontent.com/cmbant/CAMB/master/fortran/equations.f90 | уравнения возмущений и источник `T_source`; здесь же связь `z`/`sigma` с `etak` |
| `camb/fortran/results.f90` | https://raw.githubusercontent.com/cmbant/CAMB/master/fortran/results.f90 | выдача `delta_p_l_k`, `Weyl`, `T_source` |
| `camb/fortran/camb_python.f90` | https://raw.githubusercontent.com/cmbant/CAMB/master/fortran/camb_python.f90 | выходные переменные `pi_photon` и `E_2` (`outputs(Transfer_max + 5/6/7)`), нужные для сверки квадруполя |
| `camb/fortran/model.f90` | https://raw.githubusercontent.com/cmbant/CAMB/master/fortran/model.f90 | параметры точности; `BessIntBoost = 1` по умолчанию |
| `camb/fortran/camb.f90` | https://raw.githubusercontent.com/cmbant/CAMB/master/fortran/camb.f90 | чтение параметров точности, в том числе `ReadAccuracyReal(BessIntBoost)` |
| `camb/python/results.py` | https://raw.githubusercontent.com/cmbant/CAMB/master/camb/results.py | `get_cmb_transfer_data`, `get_time_evolution`, соглашение о `delta_p_l_k` |
| `camb/python/symbolic.py` | https://raw.githubusercontent.com/cmbant/CAMB/master/camb/symbolic.py | компоненты `T_source` (`mono`, `isw`, `dop`, `quad`); `eta = -2*etak/k`, `Weyl = phi` |
| `camb/python/model.py` | https://raw.githubusercontent.com/cmbant/CAMB/master/camb/model.py | список `evolve_names`, номера переменных, `AccuracyParams` |
| `camb/python/check_accuracy.py` | https://raw.githubusercontent.com/cmbant/CAMB/master/camb/check_accuracy.py | список параметров точности, включая `BessIntBoost` |

### Что именно проверено

- `DoSourceIntegration`/`DoFlatIntegration` находятся в `fortran/cmbmain.f90`,
  а не в `equations.f90`; `equations.f90` содержит уравнения и источник, но не
  сам интеграл по Бесселю. Прошлая запись в этой таблице это путала.
- `T_source` из `get_time_evolution` — это тот же источник, который CAMB
  интегрирует в `delta_p_l_k`: установка `T_source` как custom scalar source
  воспроизводит встроенный `delta_p_l_k` с точностью 0.00% при `l = 2, 3, 10,
  50, 200`.
- Ручная проекция `T_source` на равномерной χ-сетке воспроизводит
  `delta_p_l_k` с точностью 0.05–0.1% при `BessIntBoost = 5`; при
  `boost = 2` расхождение в `l = 2` при `k >= 0.03` достигает 170% и
  меняет знак.
- При `BessIntBoost = 1` (по умолчанию) CAMB обрезает низкий хвост Бесселя;
  при `l = 2` это заметно меняет `delta_p_l_k`. Для сверки низких `l` нужен
  `BessIntBoost >= 2`, но при `k >= 0.03` и `boost = 2` ещё обрезан `l = 2`:
  знак `delta_p_l_k` меняется. Ручная проекция `T_source` на равномерной
  χ-сетке совпадает с `boost = 5`, а не с `boost = 2`; поэтому в k-скане
  шага 0 используется `BessIntBoost = 5`. Исключение — `k = 0.08`: при
  `boost = 5` `l = 2` даёт `+1.096951·10⁻⁴`, при `boost = 10` и `20` —
  `−4.638703·10⁻⁶` (совпадают), `l >= 3` не меняется. Для `k = 0.08`
  используется `boost = 10`.
- `equations.f90` (около строк 1960–1972) выключает тесную связь при
  `k/opacity ≈ ep` (`ep0 = 0.01`, с поправками `AccuracyBoost` и
  second-order). Это источник критерия `k/opacity <= 0.01` для выбора
  `z = 5000` в первой ступени: при `k = 0.08` на `z = 5000`
  `k/opacity = 0.008`, на `z = 1500` — `0.096`.
- `get_time_evolution(..., vars=["Weyl"])` не нормирован как `delta_p_l_k`;
  для сравнения источников надо брать `T_source` (или `delta_p_l_k` с
  фактором `3/2`).

### Документация (не GitHub)

- https://camb.readthedocs.io/en/latest/transfer_variables.html
- https://camb.readthedocs.io/en/latest/camb.html

## Ранее использованные GitHub-источники

- `GrobeStreet/de-stress-lab` — разбор DESI DR2/CPL (модуль 5). Ссылка уже
  записана в `Linux/Первоисточники/hystory.md`; здесь не дублируется.
  Других GitHub-репозиториев в папке проекта не найдено (проверено
  `grep -rIn "github.com"` 05.12.2026).

## Замечание о версии

Локально установлен `camb==2.0.5`; снимок выше — текущий `master`
(коммит `033b501d`). Для сверки нормировок этого достаточно, но при
расхождении поведения первым делом смотреть установленную версию
(`/usr/lib/python3.14/site-packages/camb/`), а не снимок.
