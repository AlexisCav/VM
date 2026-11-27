"""
vm_borrador_03_codo_geometricco.py
Borrador 03 (revision): parte de vm_borrador_02_sympy.py e incorpora
codo_geometrico_borrador_02.

Cambio a revisar:
  se saca pi_number del calculo de balmer_number y se reemplaza por
  codo_geometrico = (1 + φ) / 5.

Formula nueva:
  balmer_number = (phi_squared / alpha) + (euler_number + codo_geometrico)
  resultado     = alpha * (balmer_number - (euler_number + codo_geometrico))
                = phi_squared   (identidad simbolica)
"""

import sympy as sp

PREC_TRABAJO = 80
DECIMALES = 52


def fmt_decimales(valor, decimales=DECIMALES):
    """Evalua con alta precision y formatea con N decimales fijos."""
    num = sp.N(valor, PREC_TRABAJO)
    return f"{num:.{decimales}f}"


def calcular_codo_geometrico(phi):
    """Codo geometrico: codo = (1 + φ) / 5  (== (3 + √5) / 10)."""
    return (1 + phi) / 5


# Constante de estructura fina (α ≈ 1/137.035999084)
alpha = sp.Rational(1, sp.Rational("137.035999084"))

# Número de Euler (e)
euler_number = sp.E

# Número Pi (π) — se conserva solo como referencia / comparacion
pi_number = sp.pi

# Número áureo (Φ)
phi = (1 + sp.sqrt(5)) / 2

# Phi al cuadrado
phi_squared = phi**2

# Codo geometrico (reemplaza a pi_number en Balmer)
codo_geometrico = calcular_codo_geometrico(phi)

# Balmer con codo en lugar de pi
balmer_number = (phi_squared / alpha) + (euler_number + codo_geometrico)

# Resultado de la formula unificadora (con codo)
resultado = alpha * (balmer_number - (euler_number + codo_geometrico))

# --- Salida para revision ---
print("=== vm_borrador_03: Balmer con codo_geometrico (sin pi) ===")
print()
print(f"phi ({DECIMALES} decimales):")
print(f"  {fmt_decimales(phi)}")
print()
print("codo_geometrico = (1 + φ) / 5")
print(f"  simbolico: {sp.simplify(codo_geometrico)}")
print(f"  numerico ({DECIMALES} decimales): {fmt_decimales(codo_geometrico)}")
print()
print(f"pi (referencia, NO usado en Balmer) ({DECIMALES} decimales):")
print(f"  {fmt_decimales(pi_number)}")
print(f"diferencia |pi - codo| ({DECIMALES} decimales):")
print(f"  {fmt_decimales(sp.Abs(pi_number - codo_geometrico))}")
print()
print(
    "balmer_number = (phi_squared / alpha) + (euler_number + codo_geometrico)"
)
print(f"  numerico ({DECIMALES} decimales): {fmt_decimales(balmer_number)}")
print()
print(
    "resultado = alpha * (balmer_number - (euler_number + codo_geometrico))"
)
print(f"  simbolico: {resultado}")
print(f"  numerico ({DECIMALES} decimales): {fmt_decimales(resultado)}")
print()
print(f"Phi^2 ({DECIMALES} decimales):")
print(f"  {fmt_decimales(phi_squared)}")
print()
print(f"alpha ({DECIMALES} decimales):")
print(f"  {fmt_decimales(alpha)}")
print()

# Comparacion con la formula anterior (la que usaba pi)
balmer_con_pi = (phi_squared / alpha) + (euler_number + pi_number)
print("Comparacion Balmer (codo) vs Balmer (pi):")
print(f"  balmer_con_codo ({DECIMALES} dec.): {fmt_decimales(balmer_number)}")
print(f"  balmer_con_pi   ({DECIMALES} dec.): {fmt_decimales(balmer_con_pi)}")
print(
    f"  diferencia      ({DECIMALES} dec.): "
    f"{fmt_decimales(sp.Abs(balmer_number - balmer_con_pi))}"
)
print()

print(
    "Queda demostrado que Phi_squared = "
    "alpha * (balmer_number - (euler_number + codo_geometrico))\n"
    "es posible con balmer_number = "
    "(phi_squared / alpha) + (euler_number + codo_geometrico),\n"
    "reemplazando pi_number por codo_geometrico."
)

assert sp.simplify(resultado - phi_squared) == 0, (
    "El resultado no es exactamente Phi al cuadrado"
)
assert sp.simplify(codo_geometrico - (3 + sp.sqrt(5)) / 10) == 0, (
    "codo_geometrico no coincide con (3 + √5)/10"
)

print()
print("Verificacion OK: resultado == Phi^2 (identidad simbolica exacta)")
print("Verificacion OK: codo == (3 + √5)/10")
