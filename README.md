# Todo lo que necesitas para entender los mercados

Los cuatro pilares de las finanzas cuantitativas (finanzas, matemáticas,
programación y física) explicados desde cero. Tiene definiciones precisas,
ejemplos que puedes comprobar y código en Python listo para ejecutar.

**184 páginas · 49 capítulos · 40 gráficas · 0 requisitos previos** · formato 185 × 260 mm

- 📘 **Libro (PDF):** <https://ontoterrorist.github.io/Math-Slop-finanza/libro.pdf>
- 🌐 **Web del libro:** <https://ontoterrorist.github.io/Math-Slop-finanza/>
- ▶️ **Código en Google Colab:** un cuaderno por capítulo, enlazado desde la web
  y desde la primera página de cada capítulo.
- ✅ **Verificación de las fuentes:** [`docs/verificacion-fuentes.md`](docs/verificacion-fuentes.md)

| Parte | Pilar | Contenido |
|---|---|---|
| I | Finanzas | Qué es un precio y de dónde sale: bonos, acciones, libros de órdenes, costes reales, datos que mienten y derivados |
| II | Matemáticas | Solo las que se usan de verdad: notación, probabilidad, estadística, álgebra lineal y cálculo |
| III | Programación | Python sin errores silenciosos: NumPy, pandas y matplotlib |
| IV | Física | Y dónde se rompe la analogía: difusión, la ecuación del calor en Black-Scholes, Kelly, Monte Carlo y matrices aleatorias |
| V | La práctica | Los cuatro pilares juntos: medir el riesgo, hacer un backtest sin engañarte y decidir cuánto arriesgar |

Cada parte termina con ejercicios resueltos.

## Cómo está hecho

Todas las salidas de código impresas en el libro salen de ejecutar el código que
las precede. Ninguna está escrita a mano. Todos los datos son simulados con
semillas fijas, así que cualquiera puede reproducirlos exactamente.

```
make fuentes   # comprueba cada DOI en Crossref y cada ISBN en Open Library
make figuras   # genera las 40 gráficas (codigo/figuras.py)
make codigo    # ejecuta el código de los 49 capítulos y genera los notebooks
make pdf       # compila el libro con XeLaTeX y genera docs/index.html
```

Requisitos para compilar: Python 3 con NumPy, pandas, SciPy y matplotlib, y
TeX Live con XeLaTeX y las fuentes Inter y JetBrains Mono. La tipografía del texto,
Source Serif 4, viene incluida en `libro/fuentes/` (licencia SIL Open Font License 1.1).

| Carpeta | Qué contiene |
|---|---|
| `libro/` | Fuente LaTeX: preámbulo, portada, capítulos y ejercicios |
| `codigo/` | Las gráficas del libro |
| `herramientas/` | Verificación de fuentes, ejecución del código, recuento de páginas y web |
| `notebooks/` | Un cuaderno de Jupyter/Colab por capítulo |
| `docs/` | Lo que se publica: el PDF, la web y el informe de fuentes |

Material educativo. Nada de lo que contiene es una recomendación de inversión.
