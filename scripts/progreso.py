# progreso.py — Muestra cuánto has avanzado en tus cursos.
# Este será uno de tus primeros programas: léelo línea por línea cuando aprendas Python.
#
# Cómo usarlo (desde la carpeta del repositorio):
#     python scripts/progreso.py

import csv                      # módulo para leer archivos CSV (tablas)
from collections import defaultdict  # diccionario que crea valores por defecto
from pathlib import Path        # para construir rutas de archivos

# Ruta al archivo cursos.csv (está una carpeta arriba de "scripts")
archivo = Path(__file__).parent.parent / "cursos.csv"

# conteo[rama][estado] = número de cursos
conteo = defaultdict(lambda: defaultdict(int))

with open(archivo, encoding="utf-8") as f:
    for fila in csv.DictReader(f):          # cada fila es un diccionario
        conteo[fila["rama"]][fila["estado"]] += 1

print("📊 Tu avance por rama\n")
for rama, estados in conteo.items():
    total = sum(estados.values())
    terminados = estados.get("terminado", 0)
    porcentaje = terminados / total * 100
    barra = "█" * int(porcentaje // 10) + "░" * (10 - int(porcentaje // 10))
    print(f"{rama:<13} {barra} {terminados}/{total} terminados ({porcentaje:.0f}%)")
