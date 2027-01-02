"""Teste une solution sur tous les cas d'un problème.

    python verifier.py P01 ma_solution.py

Ta solution lit l'entrée avec input() ou sys.stdin et écrit la réponse avec print().
"""

import subprocess
import sys
import time
from pathlib import Path

TESTS = Path(__file__).resolve().parent / "Tests"
LIMITE = 10  # secondes par test
TOLERANCE = 1e-5  # pour les nombres à virgule


def pareil(obtenu: str, attendu: str) -> bool:
    a, b = obtenu.split(), attendu.split()
    return len(a) == len(b) and all(meme_mot(x, y) for x, y in zip(a, b))


def meme_mot(x: str, y: str) -> bool:
    if x == y:
        return True
    if "." not in y:
        return False
    try:
        return abs(float(x) - float(y)) <= TOLERANCE
    except ValueError:
        return False


def main() -> int:
    if len(sys.argv) != 3:
        print("Utilisation : python verifier.py P01 ma_solution.py")
        return 2
    dossier, solution = TESTS / sys.argv[1].upper(), Path(sys.argv[2])
    cas = sorted(dossier.glob("*.in"))
    if not cas:
        print("Problème inconnu :", sys.argv[1])
        return 2
    if not solution.is_file():
        print("Fichier introuvable :", solution)
        return 2
    reussis = 0
    for entree in cas:
        attendu = entree.with_suffix(".ans").read_text(encoding="utf-8")
        debut = time.perf_counter()
        try:
            p = subprocess.run([sys.executable, str(solution)], input=entree.read_text(encoding="utf-8"),
                               capture_output=True, text=True, timeout=LIMITE)
        except subprocess.TimeoutExpired:
            print(f"Test {entree.stem} : TROP LENT (plus de {LIMITE} s)")
            continue
        duree = time.perf_counter() - debut
        if p.returncode != 0:
            erreur = p.stderr.strip().splitlines()
            print(f"Test {entree.stem} : ERREUR PYTHON  {erreur[-1] if erreur else ''}")
        elif pareil(p.stdout, attendu):
            reussis += 1
            print(f"Test {entree.stem} : OK ({duree:.2f} s)")
        else:
            print(f"Test {entree.stem} : FAUX  (compare avec {entree.with_suffix('.ans').name})")
    print(f"\n{reussis} test(s) réussi(s) sur {len(cas)}")
    return 0 if reussis == len(cas) else 1


if __name__ == "__main__":
    sys.exit(main())
