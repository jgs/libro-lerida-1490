"""Repite las cuentas del hallazgo con los datos de este repositorio. No hace falta instalar nada."""
import csv
from pathlib import Path

DATOS = Path(__file__).resolve().parent.parent / "datos"


def lee(nombre):
    with open(DATOS / nombre, encoding="utf-8", newline="") as f:
        return list(csv.DictReader(f))


# 1. ¿Cuándo entró el libro de Lérida en la colección de Ehrman?
registro = [(int(f["numero"]), f["ano_de_compra"]) for f in lee("registro-ehrman.csv")]
con_fecha = [(n, int(a)) for n, a in registro if a]
anos = [a for _, a in sorted(con_fecha)]
assert anos == sorted(anos), "los años no crecen con los números"
antes = max(q for q in con_fecha if q[0] < 1188)
despues = min(q for q in con_fecha if q[0] > 1188)
print(f"1. El número 1188 está entre el {antes[0]} ({antes[1]}) y el {despues[0]} ({despues[1]}).")
print(f"   El libro de Lérida entró hacia {antes[1]} o {despues[1]}.")

# 2. ¿A qué distancia está el otro libro de la catedral?
print(f"2. El Perotto de Tortosa es el 1199: {1199 - 1188} números después.")

# 3. ¿En qué se parecen los dos ejemplares y en qué no?
rasgos = lee("comparacion.csv")
for valor, texto in (("si", "coinciden"), ("no", "no coinciden"), ("no se sabe", "no se sabe")):
    lista = [r["rasgo"].replace("_", " ") for r in rasgos if r["coincide"] == valor]
    print(f"3. {texto}: {len(lista)} ({', '.join(lista)})")

# 4. ¿Está en orden la cronología?
fechas = [int(f["fecha"]) for f in lee("cronologia.csv")]
assert fechas == sorted(fechas), "la cronología no está en orden"
print(f"4. Cronología en orden: {len(fechas)} fechas, de {fechas[0]} a {fechas[-1]}.")

sin_leer = [f["donde"] for f in lee("donde-se-ha-buscado.csv") if f["resultado"] == "SIN LEER"]
print(f"5. Quedan {len(sin_leer)} trabajos sin leer: {'; '.join(sin_leer)}.")
