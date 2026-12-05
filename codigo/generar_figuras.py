"""Genera las gráficas del libro en libro/figuras/ (ver figuras.py)."""
import sys

import matplotlib
matplotlib.use("Agg")

import figuras  # noqa: E402

figuras.estilo()
figuras.DESTINO.mkdir(parents=True, exist_ok=True)
pedidos = set(sys.argv[1:])
n = 0
for fn in figuras.REGISTRO:
    if not pedidos or fn.cap in pedidos:
        fn()
        n += 1
        print(f"{fn.cap}: {fn.__name__}")
print(f"{n} gráficas generadas ({len(figuras.REGISTRO)} registradas en total).")
