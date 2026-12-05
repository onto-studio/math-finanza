"""Ejecuta TODO el código del libro, guarda sus salidas y genera los notebooks.

Uso:  python herramientas/ejecutar_codigo.py [c05 c06 ...]

Para cada capítulo libro/capitulos/cNN.tex:
  * extrae, en orden, los bloques \\begin{python} ... \\end{python} y
    \\begin{pythonerror} ... \\end{pythonerror};
  * los ejecuta uno tras otro en un mismo espacio de nombres (como un notebook);
    los bloques `python` deben terminar sin error y los `pythonerror` DEBEN
    lanzar una excepción (se muestra su última línea, como en un notebook);
  * escribe la salida real de cada bloque en libro/generado/salidas/cNN-k.txt,
    que el PDF incluye debajo del código: ninguna salida del libro está escrita a mano;
  * genera notebooks/cNN.ipynb con el código del capítulo y el de sus gráficas.
"""
import contextlib
import inspect
import io
import json
import re
import sys
import traceback
from pathlib import Path

import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt  # noqa: E402

RAIZ = Path(__file__).resolve().parent.parent
CAPS = RAIZ / "libro" / "capitulos"
SALIDAS = RAIZ / "libro" / "generado" / "salidas"
NOTEBOOKS = RAIZ / "notebooks"
ANCHO = 74   # caracteres que caben en una línea de código del libro

PATRON = re.compile(r"\\begin\{(python|pythonerror)\}\n(.*?)\\end\{\1\}", re.S)


def bloques(texto):
    return [(m.group(1), m.group(2).rstrip() + "\n") for m in PATRON.finditer(texto)]


def titulo(texto):
    m = re.search(r"\\chapter\{(.+?)\}\s*\n", texto)
    return re.sub(r"\\[a-z]+\{([^}]*)\}", r"\1", m.group(1)) if m else ""


def celda(tipo, fuente):
    lineas = fuente.splitlines(keepends=True)
    c = {"cell_type": tipo, "metadata": {}, "source": lineas}
    if tipo == "code":
        c.update(execution_count=None, outputs=[])
    return c


def ejecutar_capitulo(cid, avisos):
    texto = (CAPS / f"{cid}.tex").read_text()
    bs = bloques(texto)
    ns = {"__name__": "__main__"}
    plt.show = lambda *a, **k: plt.close("all")
    for f in SALIDAS.glob(f"{cid}-*.txt"):
        f.unlink()
    for k, (tipo, cod) in enumerate(bs, start=1):
        for n, linea in enumerate(cod.splitlines(), 1):
            if len(linea) > ANCHO:
                avisos.append(f"{cid} bloque {k} línea {n}: {len(linea)} caracteres")
        buf = io.StringIO()
        error = None
        with contextlib.redirect_stdout(buf):
            try:
                exec(compile(cod, f"<{cid}-{k}>", "exec"), ns)
            except Exception as e:  # noqa: BLE001
                error = e
        salida = buf.getvalue()
        if tipo == "python" and error is not None:
            traceback.print_exception(error)
            raise SystemExit(f"\n*** {cid}, bloque {k}: error inesperado ***\n{cod}")
        if tipo == "pythonerror":
            if error is None:
                raise SystemExit(f"*** {cid}, bloque {k}: se esperaba una excepción ***")
            salida += f"{type(error).__name__}: {str(error).splitlines()[0]}\n"
        plt.close("all")
        for n, linea in enumerate(salida.splitlines(), 1):
            if len(linea) > ANCHO + 4:
                avisos.append(f"{cid} salida {k} línea {n}: {len(linea)} caracteres")
        if salida.strip():
            (SALIDAS / f"{cid}-{k}.txt").write_text(salida.rstrip() + "\n")
    return texto, bs


def notebook(cid, texto, bs, figs):
    celdas = [celda("markdown",
        f"# Capítulo {int(cid[1:])}. {titulo(texto)}\n\n"
        "*Todo lo que necesitas para entender los mercados* — código del capítulo.\n\n"
        "Ejecuta las celdas en orden (menú *Entorno de ejecución → Ejecutar todas*). "
        "Solo necesita NumPy, pandas, SciPy y matplotlib, que ya vienen en Colab.")]
    for k, (tipo, cod) in enumerate(bs, start=1):
        nota = " — este bloque produce un error a propósito" if tipo == "pythonerror" else ""
        celdas.append(celda("markdown", f"### Bloque {k}{nota}"))
        celdas.append(celda("code", cod.rstrip("\n")))
    if figs:
        import figuras
        celdas.append(celda("markdown", "## Las gráficas del capítulo\n\n"
                            "El mismo código que genera las figuras del libro."))
        prep = ("import numpy as np\nimport matplotlib.pyplot as plt\n\n"
                + inspect.getsource(figuras.estilo).rstrip() + "\n\n\n"
                + inspect.getsource(figuras.guardar).rstrip() + "\n\n\n"
                + 'AZUL, NARANJA, AQUA, VIOLETA, ROJO, VERDE = "#257de0", "#f47230", '
                  '"#00b894", "#6a4ce2", "#ec4647", "#008a17"\nGRIS = "#9a9a9a"\n'
                + "GUARDAR = False\nestilo()")
        celdas.append(celda("code", prep))
        for fn in figs:
            fuente = inspect.getsource(fn).split("\n", 1)[1]   # sin el decorador
            celdas.append(celda("code", fuente.rstrip() + f"\n\n\n{fn.__name__}()"))
    nb = {"cells": celdas, "metadata": {
            "kernelspec": {"display_name": "Python 3", "language": "python", "name": "python3"},
            "language_info": {"name": "python"}, "colab": {"provenance": []}},
          "nbformat": 4, "nbformat_minor": 4}
    (NOTEBOOKS / f"{cid}.ipynb").write_text(json.dumps(nb, ensure_ascii=False, indent=1))


def main():
    SALIDAS.mkdir(parents=True, exist_ok=True)
    NOTEBOOKS.mkdir(exist_ok=True)
    sys.path.insert(0, str(RAIZ / "codigo"))
    try:
        import figuras
        por_cap = figuras.por_capitulo()
    except ImportError:
        por_cap = {}
    pedidos = sys.argv[1:] or sorted(p.stem for p in CAPS.glob("c*.tex"))
    avisos, total = [], 0
    for cid in pedidos:
        texto, bs = ejecutar_capitulo(cid, avisos)
        notebook(cid, texto, bs, por_cap.get(cid, []))
        total += len(bs)
        print(f"{cid}: {len(bs)} bloques OK", flush=True)
    for a in avisos:
        print("AVISO línea larga:", a)
    print(f"Total: {total} bloques ejecutados sin errores en {len(pedidos)} capítulos.")


if __name__ == "__main__":
    main()
