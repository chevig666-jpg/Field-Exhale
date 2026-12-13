"""Провенанс TH: хэши кода, который производит TH/EH, и кода проекции.

G4-meta запирает «не тот фон» хэшем bg_sha256.  Тот же класс закрытия нужен
для «не тот код»: фикс квадратуры Delta_phi не должен ни менять базу G4, ни
проходить незамеченным, если он всё-таки задел TH.

Два хэша, оба по AST (форматирование и комментарии не влияют, правки
docstring внутри функции — влияют):

  th_sha256   модуль cmb11b.py без узлов weyl_from_profile/weyl_l_uniform:
              всё, что считает solve/source/theta/E_l.
  proj_sha256 AST только этих двух узлов; "none", если их в версии нет.

Печатает пары (коммит, th_sha256, proj_sha256).
"""
import ast
import hashlib
import subprocess
import sys
from pathlib import Path

REPO = Path(__file__).resolve().parents[4]
REL = "Linux/Расчётные-машины/Оптимизация/cmb11b.py"
WEYL = ("weyl_from_profile", "weyl_l_uniform")


def module_source(rev):
    if rev == "WORKTREE":
        return (REPO / REL).read_text()
    return subprocess.run(["git", "-C", str(REPO), "show", f"{rev}:{REL}"],
                          check=True, capture_output=True, text=True).stdout


def hashes(src):
    tree = ast.parse(src)
    weyl = [n for n in tree.body
            if isinstance(n, ast.FunctionDef) and n.name in WEYL]
    proj = hashlib.sha256(
        "".join(ast.dump(n) for n in weyl).encode()).hexdigest() if weyl else "none"
    rest = ast.Module(
        body=[n for n in tree.body if n not in weyl], type_ignores=[])
    return hashlib.sha256(ast.dump(rest).encode()).hexdigest(), proj


def main():
    revs = sys.argv[1:] or ["HEAD"]
    for rev in revs:
        th, pr = hashes(module_source(rev))
        print(f"{rev:10s} th={th}  proj={pr}")


if __name__ == "__main__":
    main()
