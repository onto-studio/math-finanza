"""Escribe el número real de páginas del PDF para la portada."""
import subprocess
from pathlib import Path

LIBRO = Path(__file__).resolve().parent.parent / "libro"
info = subprocess.run(["pdfinfo", str(LIBRO / "main.pdf")], capture_output=True, text=True).stdout
paginas = next(int(l.split()[1]) for l in info.splitlines() if l.startswith("Pages:"))
(LIBRO / "generado" / "numpaginas.tex").write_text(f"\\newcommand{{\\numpaginas}}{{{paginas}}}\n")
print(f"{paginas} páginas")
