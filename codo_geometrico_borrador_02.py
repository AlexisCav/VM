"""
codo_geometrico_borrador_02.py
Borrador 02 de codo_geometrico.py: misma formula, salida numerica con al
menos 52 decimales de precision real (SymPy; no float IEEE 754).

Nota sobre el original: math.sqrt + float solo aporta ~15 digitos utiles;
imprimir con :.52f rellena cifras sin precision genuina.
"""

import sympy as sp

PREC_TRABAJO = 80
DECIMALES = 52


def fmt_decimales(valor, decimales=DECIMALES) -> str:
    """Evalua con alta precision y formatea con N decimales fijos."""
    num = sp.N(valor, PREC_TRABAJO)
    return f"{num:.{decimales}f}"


def calcular_phi():
    """Numero aureo φ = (1 + √5) / 2 (expresion simbolica exacta)."""
    return (1 + sp.sqrt(5)) / 2


def calcular_codo_geometrico(phi=None):
    """Codo geometrico: codo = (1 + φ) / 5."""
    if phi is None:
        phi = calcular_phi()
    return (1 + phi) / 5


def main():
    phi = calcular_phi()
    codo = calcular_codo_geometrico(phi)
    # Forma algebraica equivalente: (3 + √5) / 10
    codo_alt = (3 + sp.sqrt(5)) / 10

    print("Calculo del codo geometrico usando el numero φ (phi)")
    print()
    print("Fórmula: φ = (1 + √5) / 2")
    print(f"φ ({DECIMALES} decimales): {fmt_decimales(phi)}")
    print()
    print("Fórmula: codo = (1 + φ) / 5")
    print(f"  simbolico: {codo}")
    print(f"  equivalente: (3 + √5) / 10 = {codo_alt}")
    print(f"codo ({DECIMALES} decimales): {fmt_decimales(codo)}")
    print()

    assert sp.simplify(codo - codo_alt) == 0, (
        "codo y (3 + √5)/10 no coinciden simbolicamente"
    )
    print("Verificacion OK: (1 + φ)/5 == (3 + √5)/10 (identidad simbolica)")


if __name__ == "__main__":
    main()
