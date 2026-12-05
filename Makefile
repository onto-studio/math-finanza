# Construye el libro completo:  make
#   make fuentes   -> verifica la bibliografía (Crossref / Open Library)
#   make figuras   -> genera las 40 gráficas
#   make codigo    -> ejecuta todo el código y genera salidas y notebooks
#   make pdf       -> compila el PDF (libro/main.pdf -> docs/libro.pdf) y docs/index.html
PY ?= python3

all: fuentes figuras codigo pdf

fuentes:
	$(PY) herramientas/verificar_fuentes.py

figuras:
	cd codigo && $(PY) generar_figuras.py

codigo:
	$(PY) herramientas/ejecutar_codigo.py

pdf:
	cd libro && latexmk -xelatex -interaction=nonstopmode -halt-on-error main.tex
	$(PY) herramientas/contar_paginas.py
	cd libro && xelatex -interaction=nonstopmode -halt-on-error main.tex > /dev/null
	cp libro/main.pdf docs/libro.pdf
	$(PY) herramientas/generar_indice.py

.PHONY: all fuentes figuras codigo pdf
