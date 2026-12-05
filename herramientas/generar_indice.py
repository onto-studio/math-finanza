"""Genera docs/index.html, la portada web del libro para GitHub Pages.

Lee los títulos de los capítulos de libro/capitulos/*.tex y el número de
páginas de libro/generado/numpaginas.tex, de modo que la web siempre
coincide con el PDF.
"""
import html
import re
from pathlib import Path

RAIZ = Path(__file__).resolve().parent.parent
REPO = "https://github.com/ontoterrorist/Math-Slop-finanza"
COLAB = ("https://colab.research.google.com/github/ontoterrorist/"
         "Math-Slop-finanza/blob/gh-pages/notebooks")

PARTES = [
    ("I", "Finanzas", "Qué es un precio y de dónde sale",
     "Bonos, acciones, libros de órdenes, costes reales, datos que mienten "
     "y derivados.", "#1F6FB2", range(1, 12)),
    ("II", "Matemáticas", "Solo las que se usan de verdad",
     "La notación, la probabilidad, la estadística, el álgebra lineal y el "
     "cálculo que se usan de verdad, y ninguno más.", "#2E8B57",
     range(12, 24)),
    ("III", "Programación", "Python sin errores silenciosos",
     "NumPy, pandas y matplotlib, con los errores que no dan ningún mensaje "
     "de error y aun así invalidan un análisis.", "#8E44AD", range(24, 32)),
    ("IV", "Física", "Y dónde se rompe la analogía",
     "Difusión, la ecuación del calor dentro de Black-Scholes, Kelly, Monte "
     "Carlo y matrices aleatorias.", "#D35400", range(32, 42)),
    ("V", "La práctica", "Los cuatro pilares, trabajando juntos",
     "Medir el riesgo de verdad, hacer un backtest sin engañarte y decidir "
     "cuánto arriesgar.", "#B03A2E", range(42, 50)),
]


def titulo(n):
    tex = (RAIZ / "libro" / "capitulos" / f"c{n:02d}.tex").read_text("utf-8")
    return re.search(r"\\chapter\{(.+?)\}\n", tex).group(1)


def paginas():
    f = RAIZ / "libro" / "generado" / "numpaginas.tex"
    m = re.search(r"\{(\d+)\}\s*$", f.read_text("utf-8"))
    return m.group(1) if m else "—"


def parte_html(num, pilar, tit, desc, color, caps):
    filas = "\n".join(
        f'<li><span class="n">{n}</span>'
        f'<span class="t">{html.escape(titulo(n))}</span>'
        f'<a href="{COLAB}/c{n:02d}.ipynb" title="Abrir el código del '
        f'capítulo {n} en Google Colab">Colab&nbsp;↗</a></li>'
        for n in caps)
    return f"""
<section class="parte" style="--c:{color}">
  <header>
    <div class="num">{num}</div>
    <div><p class="pilar">Parte {num} · {pilar}</p>
      <h3>{tit}</h3><p class="desc">{desc}</p></div>
  </header>
  <ol>{filas}</ol>
  <p class="ej">+ Ejercicios con solución de la parte {num}</p>
</section>"""


def main():
    partes = "\n".join(parte_html(*p) for p in PARTES)
    pag = paginas()
    pagina = f"""<!DOCTYPE html>
<html lang="es">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>Todo lo que necesitas para entender los mercados</title>
<meta name="description" content="Los cuatro pilares de las finanzas
cuantitativas, finanzas, matemáticas, programación y física, explicados desde
cero. Libro en PDF y código en Google Colab.">
<style>
:root {{ --tinta:#1B2A41; --gris:#5F6B7A; --fondo:#F4F6F8; --borde:#e3e7ec; }}
* {{ box-sizing:border-box; }}
body {{ margin:0; font:16px/1.6 system-ui,-apple-system,"Segoe UI",Roboto,
  sans-serif; color:var(--tinta); background:#fff; }}
a {{ color:inherit; }}
.hero {{ background:var(--tinta); color:#fff; padding:56px 20px 40px; }}
.hero .w {{ max-width:920px; margin:0 auto; }}
main {{ max-width:960px; margin:0 auto; }}
.franja {{ display:flex; height:6px; }}
.franja span {{ flex:1; }}
.kicker {{ font-size:13px; letter-spacing:.14em; text-transform:uppercase;
  opacity:.75; margin:0 0 12px; }}
h1 {{ font-size:clamp(32px,6vw,52px); line-height:1.05; margin:0 0 16px;
  letter-spacing:-.02em; }}
.sub {{ font-size:19px; max-width:640px; opacity:.9; margin:0 0 28px; }}
.stats {{ display:flex; flex-wrap:wrap; gap:28px; margin:0 0 32px; }}
.stats b {{ display:block; font-size:34px; line-height:1; }}
.stats span {{ font-size:13px; opacity:.75; }}
.botones {{ display:flex; flex-wrap:wrap; gap:12px; }}
.btn {{ display:inline-block; padding:12px 20px; border-radius:6px;
  text-decoration:none; font-weight:600; border:1px solid rgba(255,255,255,.4); }}
.btn.prim {{ background:#fff; color:var(--tinta); border-color:#fff; }}
.btn:hover {{ opacity:.88; }}
main {{ padding:40px 20px 64px; }}
h2 {{ font-size:24px; margin:40px 0 16px; }}
.rasgos {{ display:grid; grid-template-columns:repeat(auto-fit,minmax(200px,1fr));
  gap:16px; }}
.rasgo {{ background:var(--fondo); border-radius:8px; padding:16px 18px; }}
.rasgo h4 {{ margin:0 0 6px; font-size:16px; }}
.rasgo p {{ margin:0; font-size:14.5px; color:var(--gris); }}
.parte {{ border:1px solid var(--borde); border-left:4px solid var(--c);
  border-radius:8px; margin:0 0 20px; overflow:hidden; }}
.parte header {{ display:flex; gap:16px; padding:18px 20px 8px; }}
.parte .num {{ font-size:34px; font-weight:800; color:var(--c); min-width:52px;
  line-height:1; }}
.pilar {{ margin:0; font-size:12.5px; font-weight:700; letter-spacing:.1em;
  text-transform:uppercase; color:var(--c); }}
.parte h3 {{ margin:2px 0 4px; font-size:20px; }}
.desc {{ margin:0; color:var(--gris); font-size:14.5px; }}
.parte ol {{ list-style:none; margin:8px 0 0; padding:0 20px; }}
.parte li {{ display:flex; align-items:baseline; gap:12px; padding:7px 0;
  border-top:1px solid var(--borde); font-size:15px; }}
.parte li .n {{ color:var(--gris); font-variant-numeric:tabular-nums;
  min-width:22px; text-align:right; font-size:13px; }}
.parte li .t {{ flex:1; }}
.parte li a {{ font-size:13px; font-weight:600; color:var(--c);
  text-decoration:none; white-space:nowrap; }}
.parte li a:hover {{ text-decoration:underline; }}
.ej {{ margin:0; padding:8px 20px 14px 54px; font-size:13.5px; color:var(--gris);
  border-top:1px solid var(--borde); }}
footer {{ border-top:1px solid var(--borde); color:var(--gris); font-size:13.5px;
  padding:24px 20px; text-align:center; }}
</style>
</head>
<body>
<div class="franja"><span style="background:#1F6FB2"></span>
<span style="background:#2E8B57"></span><span style="background:#8E44AD"></span>
<span style="background:#D35400"></span><span style="background:#B03A2E"></span></div>
<div class="hero"><div class="w">
  <p class="kicker">Finanzas · Matemáticas · Programación · Física</p>
  <h1>Todo lo que necesitas para entender los mercados</h1>
  <p class="sub">Los cuatro pilares de las finanzas cuantitativas, explicados
  desde cero. Con definiciones precisas, ejemplos que puedes comprobar y código
  en Python listo para ejecutar.</p>
  <div class="stats">
    <div><b>{pag}</b><span>páginas</span></div>
    <div><b>49</b><span>capítulos</span></div>
    <div><b>40</b><span>gráficas</span></div>
    <div><b>0</b><span>requisitos previos</span></div>
  </div>
  <div class="botones">
    <a class="btn prim" href="libro.pdf">Descargar el libro (PDF)</a>
    <a class="btn" href="{REPO}">Código fuente en GitHub</a>
    <a class="btn" href="{REPO}/blob/gh-pages/verificacion-fuentes.md">Verificación de las fuentes</a>
  </div>
</div></div>
<main>
  <div class="rasgos">
    <div class="rasgo"><h4>Definiciones precisas</h4><p>Cada idea se explica
    desde cero, con rigor y sin saltarse pasos.</p></div>
    <div class="rasgo"><h4>Ejemplos que puedes comprobar</h4><p>Ejemplos
    numéricos para ver cada concepto funcionando con números de verdad.</p></div>
    <div class="rasgo"><h4>Código listo para ejecutar</h4><p>Cada capítulo
    tiene su cuaderno de Google Colab: se abre en el navegador sin instalar
    nada.</p></div>
    <div class="rasgo"><h4>Ejercicios con solución</h4><p>En cada parte, para
    comprobar que lo has entendido antes de seguir.</p></div>
  </div>
  <h2>Contenido</h2>
  {partes}
  <h2>Fuentes</h2>
  <p>Las 52 referencias de la bibliografía se han comprobado una a una contra
  su registro oficial: los DOI en Crossref y los ISBN en Open Library. El
  informe completo, con lo que devolvió cada registro, está en
  <a href="{REPO}/blob/gh-pages/verificacion-fuentes.md">verificacion-fuentes.md</a>.</p>
</main>
<footer>Material educativo. Nada de lo que contiene es una recomendación de
inversión. Los datos de los ejemplos son simulados para que cualquiera pueda
reproducirlos.</footer>
</body>
</html>
"""
    (RAIZ / "docs" / "index.html").write_text(pagina, "utf-8")
    print("docs/index.html generado")


if __name__ == "__main__":
    main()
