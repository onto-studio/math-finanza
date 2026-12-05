"""Comprueba que todas las fuentes del libro existen y genera la bibliografía.

Uso:  python herramientas/verificar_fuentes.py

* DOI  -> https://api.crossref.org/works/<doi>   (título, año, primer autor)
* ISBN -> https://openlibrary.org/isbn/<isbn>.json (título)

Escribe:
  docs/verificacion-fuentes.md      informe legible con el resultado de cada fuente
  libro/generado/bibliografia.tex   solo con las fuentes verificadas
Sale con código 1 si alguna fuente no se puede verificar.
"""
import difflib
import json
import re
import sys
import time
import unicodedata
import urllib.parse
import urllib.request
from pathlib import Path

sys.path.insert(0, str(Path(__file__).parent))
from fuentes import FUENTES  # noqa: E402

RAIZ = Path(__file__).resolve().parent.parent
UA = {"User-Agent": "verificador-bibliografia/1.0 (libro educativo)"}


def get_json(url, intentos=4):
    for i in range(intentos):
        try:
            req = urllib.request.Request(url, headers=UA)
            with urllib.request.urlopen(req, timeout=30) as r:
                return json.load(r)
        except urllib.error.HTTPError as e:
            if e.code == 404:
                return None
            time.sleep(2 ** i)
        except Exception:
            time.sleep(2 ** i)
    return None


def norm(s):
    s = unicodedata.normalize("NFKD", s or "")
    s = "".join(c for c in s if not unicodedata.combining(c)).lower()
    s = re.sub(r"<[^>]+>", " ", s)          # etiquetas jats/html de crossref
    return re.sub(r"[^a-z0-9]+", " ", s).strip()


def parecido(a, b):
    a, b = norm(a), norm(b)
    if not a or not b:
        return 0.0
    if a in b or b in a:
        return 1.0
    return difflib.SequenceMatcher(None, a, b).ratio()


def primer_apellido(autores):
    return norm(autores.split(",")[0])


def verificar_doi(f):
    data = get_json("https://api.crossref.org/works/" + urllib.parse.quote(f["doi"]))
    if not data:
        return False, "DOI no encontrado en Crossref"
    m = data["message"]
    titulo = " ".join(m.get("title", [])) + " " + " ".join(m.get("subtitle", []))
    anios = set()
    for k in ("published-print", "published-online", "issued", "published"):
        if k in m and m[k].get("date-parts") and m[k]["date-parts"][0][0]:
            anios.add(m[k]["date-parts"][0][0])
    familias = [norm(a.get("family", a.get("name", ""))) for a in m.get("author", m.get("editor", []))]
    p = parecido(f["titulo"], titulo)
    ok_t = p >= 0.80
    ok_a = any(abs(a - f["anio"]) <= 1 for a in anios) if anios else False
    ape = primer_apellido(f["autores"])
    ok_autor = (not familias) or any(ape in fam or fam in ape for fam in familias if fam)
    detalle = f"Crossref: «{titulo.strip()}» ({', '.join(map(str, sorted(anios)))}); similitud título {p:.2f}"
    if not ok_t:
        detalle += " — EL TÍTULO NO COINCIDE"
    if not ok_a:
        detalle += " — EL AÑO NO COINCIDE"
    if not ok_autor:
        detalle += f" — EL AUTOR NO COINCIDE ({familias})"
    return ok_t and ok_a and ok_autor, detalle


def verificar_isbn(f):
    data = get_json(f"https://openlibrary.org/isbn/{f['isbn']}.json")
    if not data:
        return False, "ISBN no encontrado en Open Library"
    titulo = data.get("title", "") + " " + data.get("subtitle", "")
    p = parecido(f["titulo"].split(":")[0], titulo)
    detalle = f"Open Library: «{titulo.strip()}», {data.get('publish_date', '¿?')}; similitud título {p:.2f}"
    ok = p >= 0.80
    if not ok:
        detalle += " — EL TÍTULO NO COINCIDE"
    return ok, detalle


def tex(s):
    return (s.replace("&", r"\&").replace("_", r"\_").replace("#", r"\#")
             .replace("%", r"\%").replace("…", r"\ldots{}"))


def entrada_tex(f):
    if f["tipo"] == "articulo":
        cuerpo = (f"{tex(f['autores'])} ({f['anio']}). «{tex(f['titulo'])}». "
                  f"\\emph{{{tex(f['revista'])}}}, {f['datos']}.")
    else:
        ed = f" {f['edicion']}" if f.get("edicion") else ""
        cuerpo = f"{tex(f['autores'])} ({f['anio']}). \\emph{{{tex(f['titulo'])}}}.{ed} {tex(f['editorial'])}."
    if f.get("doi"):
        cuerpo += f" \\doi{{{f['doi']}}}"
    if f.get("isbn"):
        cuerpo += f" ISBN {f['isbn']}."
    return f"\\bibitem{{{f['clave']}}} {cuerpo}"


def main():
    claves = [f["clave"] for f in FUENTES]
    assert len(claves) == len(set(claves)), "claves repetidas"
    citadas = set()
    for t in (RAIZ / "libro").rglob("*.tex"):
        for grupo in re.findall(r"\\cite[tp]?\*?(?:\[[^\]]*\])?\{([^}]+)\}", t.read_text()):
            citadas.update(c.strip() for c in grupo.split(","))
    desconocidas = citadas - set(claves)

    filas, ok_total, verificadas = [], True, []
    for f in FUENTES:
        ok, det = verificar_doi(f) if f.get("doi") else verificar_isbn(f)
        ident = f"DOI {f['doi']}" if f.get("doi") else f"ISBN {f['isbn']}"
        estado = "✅" if ok else "❌"
        filas.append(f"| {estado} | `{f['clave']}` | {f['autores']} ({f['anio']}) | {ident} | {det} |")
        print(estado, f["clave"], "-", det, flush=True)
        ok_total &= ok
        if ok:
            verificadas.append(f)
        time.sleep(0.3)

    sin_citar = sorted(set(claves) - citadas)
    informe = [
        "# Verificación de fuentes",
        "",
        "Generado automáticamente por `herramientas/verificar_fuentes.py`. Cada DOI se ha",
        "consultado en el registro oficial de Crossref y cada ISBN en Open Library; se",
        "comprueba que el identificador existe y que el título, el año y el primer autor",
        "coinciden con lo que se cita en el libro.",
        "",
        f"**Resultado: {len(verificadas)} de {len(FUENTES)} fuentes verificadas.**",
        "",
        "| | Clave | Autores (año) | Identificador | Lo que dice el registro |",
        "|---|---|---|---|---|",
        *filas,
        "",
    ]
    if desconocidas:
        informe.append(f"Citas en el texto sin entrada en la base de datos: {', '.join(sorted(desconocidas))}")
        ok_total = False
    if sin_citar:
        informe.append(f"Fuentes de la bibliografía no citadas en el texto: {', '.join(sin_citar)}")
    (RAIZ / "docs" / "verificacion-fuentes.md").write_text("\n".join(informe) + "\n")

    orden = sorted(verificadas, key=lambda f: (norm(f["autores"]), f["anio"]))
    (RAIZ / "libro" / "generado").mkdir(parents=True, exist_ok=True)
    (RAIZ / "libro" / "generado" / "bibliografia.tex").write_text(
        "\\begin{thebibliography}{99}\n" + "\n\n".join(entrada_tex(f) for f in orden)
        + "\n\\end{thebibliography}\n")
    print(f"\n{len(verificadas)}/{len(FUENTES)} verificadas; citas desconocidas: {sorted(desconocidas)}")
    sys.exit(0 if ok_total else 1)


if __name__ == "__main__":
    main()
