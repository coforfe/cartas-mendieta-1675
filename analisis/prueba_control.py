"""Prueba de control de la clave v9d (Andrew Beling) en las dos cartas de Mendieta.

Protocolo escrito antes de ejecutarla: resultados/prueba_control_protocolo.md.
Modelo: trigramas de letras (suavizado add-one) de la lectura de Beling de 2414n089 y del claro de las cartas.
Puntuación: media de log2 P(letra | dos anteriores) sobre la salida de la clave. Control negativo: 200 tablas
barajadas por clase de signo. Control positivo: la lectura de Beling de 2414n073, que no entra en el modelo.
Uso: python3 -I analisis/prueba_control.py .  -> resultados/prueba_control_v1.txt
"""
import math
import random
import re
import sys
import unicodedata
from collections import Counter
from pathlib import Path

RAIZ = Path(sys.argv[1] if len(sys.argv) > 1 else ".")
sys.path.insert(0, str(RAIZ / "analisis"))
import aplicar  # noqa: E402

BELING = RAIZ / "datos/ajenos/condestable1675"
aplicar.raiz = RAIZ
CLAVE = aplicar.leer_clave(BELING / "verification/key_v9d.tsv")
CARTAS = {"8may1675": "carta_8may1675_v1.txt", "4jul1675": "carta_4jul1675_v1.txt"}


def letras(txt):
    txt = unicodedata.normalize("NFD", txt.lower())
    txt = "".join(c for c in txt if c.isalpha() and not unicodedata.combining(c))
    return txt.replace("v", "u").replace("j", "i")


def lectura_beling(nombre):
    """Texto de una lectura de Beling: solo los renglones **ref**, sin notas [..] ni marcas «»."""
    partes = []
    for l in (BELING / "reading" / nombre).read_text(encoding="utf-8").splitlines():
        m = re.match(r"\*\*[^*]+\*\*\s*(.*)", l)
        if m:
            t = re.sub(r"\[[^\]]*\]", " ", m.group(1))
            partes.append(t.replace("«", "").replace("»", "").replace("V.E.", "ue"))
    return letras(" ".join(partes))


claro = []
for f in CARTAS.values():
    for _, resto in aplicar.lineas(RAIZ / "transcripcion" / f):
        claro += re.findall(r"«([^»]*)»", resto)
entreno = lectura_beling("2414n089_reading_keyv9.md") + letras(" ".join(claro).replace("V.E.", "ue"))
ALFA = sorted(set(entreno))
tri = Counter(entreno[i:i + 3] for i in range(len(entreno) - 2))
bi = Counter(entreno[i:i + 2] for i in range(len(entreno) - 1))


def puntua(txt):
    txt = "".join(c for c in txt if c in ALFA)
    if len(txt) < 3:
        return float("nan")
    s = sum(math.log2((tri[txt[i - 2:i + 1]] + 1) / (bi[txt[i - 2:i]] + len(ALFA))) for i in range(2, len(txt)))
    return s / (len(txt) - 2)


def salida(clave, f):
    aplicar.clave = clave
    txt = "".join(re.sub(r"«[^»]*»", "", aplicar.salida(resto)) for _, resto in aplicar.lineas(RAIZ / "transcripcion" / f))
    return letras(re.sub(r"\[[^\]]*\]", "", txt))


def clase(s):
    if re.fullmatch(r"\d+:?", s):
        return "numero"
    if s.startswith("sg_") or s.startswith("#"):
        return None
    return {1: "letra", 2: "par"}.get(len(s), "codigo")


grupos = {}
for s in CLAVE:
    c = clase(s)
    if c:
        grupos.setdefault(c, []).append(s)
rng = random.Random(1675)
barajadas = []
for _ in range(200):
    t = dict(CLAVE)
    for c, ss in grupos.items():
        vals = [CLAVE[s] for s in ss]
        rng.shuffle(vals)
        t.update(zip(ss, vals))
    barajadas.append(t)

out = ["Prueba de control de la clave v9d (condestable1675, Andrew Beling, commit 82c0fe3) en las cartas de Mendieta.",
       f"Modelo de trigramas: {len(entreno)} letras (lectura de Beling de 2414n089 + claro de las dos cartas); alfabeto {len(ALFA)}.",
       f"Clases barajadas: " + ", ".join(f"{c} {len(v)}" for c, v in sorted(grupos.items())) + "; signos con barra fijos.",
       f"Control positivo, lectura de Beling de 2414n073 (fuera del modelo): {puntua(lectura_beling('2414n073_reading_keyv9.md')):.3f} bits por letra",
       ""]
for nombre, f in CARTAS.items():
    real_txt = salida(CLAVE, f)
    real = puntua(real_txt)
    ctrl = sorted(puntua(salida(t, f)) for t in barajadas)
    iguales_o_mas = sum(c >= real for c in ctrl)
    out.append(f"{nombre}: {len(real_txt)} letras de salida; clave real {real:.3f}; 200 barajadas: mediana {ctrl[100]:.3f}, "
               f"máxima {ctrl[-1]:.3f}; barajadas con puntuación igual o mayor que la real: {iguales_o_mas}")
aplicar.clave = CLAVE
(RAIZ / "resultados" / "prueba_control_v1.txt").write_text("\n".join(out) + "\n", encoding="utf-8")
print("\n".join(out))
