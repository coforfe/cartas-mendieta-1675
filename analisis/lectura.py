"""Monta la lectura de las dos cartas de Mendieta, la coteja letra a letra con la salida literal de la clave y cuenta.

Entrada:
  transcripcion/carta_*_v1.txt  copia de los signos (con transcripcion/decisiones.tsv aplicado)
  transcripcion/lectura_*_cifra_v1.tsv  lectura palabra a palabra de los renglones con cifra (escrita a mano)
  datos/ajenos/condestable1675/verification/key_v9d.tsv  clave v9d de Andrew Beling, sin cambios
Salida:
  resultados/lectura_<carta>_v1.txt, resultados/salida_literal_<carta>_v1.txt, resultados/recuento_v1.json

Cotejo: en cada renglón, las palabras leídas deben dar exactamente, en orden, las letras que da la clave.
Lo que va entre [ ] (hueco) o ⟨ ⟩ (signo que no se cuenta) puede corresponder a cualquier cosa; una letra
leída nunca puede corresponder a un signo sin valor o dudoso. Se igualan u/v, i/j, mayúsculas, acentos y ñ/n,
y V.E. = «ue» (el valor del 120 en la clave). Si un renglón no casa, el programa se para y lo dice.

Recuento (regla de Cyphersolver, estricta): solo palabras de la parte cifrada; una palabra con algo entre [ ]
es hueco; [...] es una palabra sin leer y [... N] son N; las palabras partidas a final de renglón cuentan una vez;
⟨·?⟩ (nulo dudoso) y ⟨?⟩ (signo de valor o extensión desconocidos) no se cuentan.
Uso: python3 -I analisis/lectura.py .
"""
import json
from collections import Counter
import re
import sys
import unicodedata
from pathlib import Path

RAIZ = Path(sys.argv[1] if len(sys.argv) > 1 else ".")
sys.path.insert(0, str(RAIZ / "analisis"))
import aplicar  # noqa: E402

aplicar.raiz = RAIZ
aplicar.clave = aplicar.leer_clave(RAIZ / "datos/ajenos/condestable1675/verification/key_v9d.tsv")

CARTAS = {
    "8may1675": ("carta_8may1675_v1.txt", "lectura_8may1675_cifra_v1.tsv",
                 "Carta de don José de Mendieta al duque de Villahermosa (inferido), Madrid, 8-5-1675. BNE Mss/2414 n.º 88, ff. 267r-269r (visor, tomo 7, imágenes 270 R a 272 R)."),
    "4jul1675": ("carta_4jul1675_v1.txt", "lectura_4jul1675_cifra_v1.tsv",
                 "Carta de don José de Mendieta al duque de Villahermosa (inferido), Madrid, 4-7-1675. BNE Mss/2414 n.º 90, ff. 273r-276v (visor, tomo 7, imágenes 276 R a 280 L)."),
}

CABECERA = """# {titulo}
# Lectura con la clave v9d de condestable1675 (Andrew Beling, Cyphersolver, commit 82c0fe3), sin cambiar ningún valor.
# Un renglón de la lectura por cada renglón del original. Se conserva la ortografía que da la cifra (hazienda, hera,
#   consigiente, tamvién, canpaña, aogos, corespondiente). Son nuestras las mayúsculas, la puntuación, los acentos,
#   u/v y la división en palabras.
# Signos:
#   palabra      leída entera con la clave v9d
#   [palabra]    hueco: una letra o sílaba suplida, tapada por el pliegue, dudosa, o distinta de la que da la clave
#                (también los descuidos del que cifró: [tener] donde la cifra da «teler»). Cuenta como hueco.
#   [...]        palabra sin leer; [... 2] = dos palabras. Cuenta como hueco.
#   ⟨·?⟩         signo dudoso que la clave da como nulo; ⟨?⟩ signo de valor o extensión desconocidos. No se cuentan.
#   «…»          texto en claro del original (no se cuenta).
"""


def norm(s):
    s = s.replace("V.E.", "ue").replace("v.e.", "ue")
    s = unicodedata.normalize("NFD", s.lower())
    s = "".join(c for c in s if (c.isalpha() or c == "§") and not unicodedata.combining(c))
    return s.replace("v", "u").replace("j", "i")


def norm_clave(txt):
    txt = re.sub(r"«[^»]*»", "", txt)
    txt = re.sub(r"\[[^\]]*\]", "§", txt)
    return norm(txt)


def patron(lectura):
    txt = re.sub(r"«[^»]*»", " ", lectura)
    partes = []
    for tok in txt.split():
        if tok.startswith("⟨") or "[" in tok or "]" in tok:
            partes.append("(?:.*?)")
        else:
            lit = norm(tok)
            if lit:
                partes.append(re.escape(lit))
    return "".join(partes)


def contar(renglones):
    junto = ""
    for txt in renglones:
        t = re.sub(r"«[^»]*»", " ", txt)
        t = re.sub(r"⟨[^⟩]*⟩", " ", t).strip()
        if junto.endswith("-"):
            junto = junto[:-1] + t
        else:
            junto += " " + t
    leidas, huecos, lista = 0, 0, []
    for m in re.finditer(r"\[\.\.\.(?: (\d+))?\]|\S+", junto):
        tok = m.group(0)
        if tok.startswith("[..."):
            n = int(m.group(1) or 1)
            huecos += n
            lista.append(tok)
        elif "[" in tok or "]" in tok:
            huecos += 1
            lista.append(tok)
        elif norm(tok):
            leidas += 1
    return leidas, huecos, lista


resumen = {}
fallos = []
signos = {}
for nombre, (f_copia, f_lect, titulo) in CARTAS.items():
    copia = aplicar.lineas(RAIZ / "transcripcion" / f_copia)
    lect = {}
    for l in (RAIZ / "transcripcion" / f_lect).read_text(encoding="utf-8").splitlines():
        if l.strip():
            ref, _, txt = l.partition("\t")
            assert ref not in lect, f"renglón repetido en la lectura: {ref}"
            lect[ref] = txt
    refs = [r for r, _ in copia]
    sobran = set(lect) - set(refs)
    assert not sobran, f"renglones de la lectura que no están en la copia: {sorted(sobran)}"
    salida_lit, lectura_out, cifrados = [], [], []
    for ref, resto in copia:
        sal = aplicar.salida(resto)
        salida_lit.append(f"{ref}\t{resto}\t{sal}")
        solo_claro = not re.sub(r"«[^»]*»", "", resto).strip()
        if solo_claro:
            assert ref not in lect, f"{ref}: renglón solo en claro con lectura"
            lectura_out.append(f"{ref}\t{resto}")
            continue
        assert ref in lect, f"{ref}: renglón con cifra sin lectura"
        txt = lect[ref]
        assert re.findall(r"«[^»]*»", txt) == re.findall(r"«[^»]*»", resto), f"{ref}: el claro no coincide con la copia"
        clave_n = norm_clave(sal)
        if not re.fullmatch(patron(txt), clave_n):
            fallos.append(f"NO CASA {nombre} {ref}\n  lectura: {txt}\n  clave:   {clave_n}\n  patrón:  {patron(txt)}")
        lectura_out.append(f"{ref}\t{txt}")
        cifrados.append(txt)
    (RAIZ / "resultados" / f"linea_a_linea_{nombre}_v1.txt").write_text(
        f"# {titulo}\n# Renglón a renglón: signos copiados | salida literal de la clave v9d | lectura.\n"
        + "\n".join(f"{a}\n  signos:  {b}\n  clave:   {c}\n  lectura: {d.split(chr(9), 1)[1]}"
                    for (a, b, c), d in zip((x.split("\t") for x in salida_lit), lectura_out)) + "\n", encoding="utf-8")
    for _, resto in copia:
        for tipo, t in aplicar.trozos(resto):
            if tipo == "signo" and aplicar.valor(t) != "":
                signos.setdefault(t.strip(".,;:").rstrip("?…"), Counter())[nombre] += 1
    leidas, huecos, lista = contar(cifrados)
    total = leidas + huecos
    resumen[nombre] = {"palabras": total, "leidas": leidas, "huecos": huecos,
                       "proporcion_leida": round(leidas / total, 4), "renglones_cifrados": len(cifrados),
                       "huecos_detalle": lista}
    (RAIZ / "resultados" / f"lectura_{nombre}_v1.txt").write_text(
        CABECERA.format(titulo=titulo) + "\n".join(lectura_out) + "\n", encoding="utf-8")
    (RAIZ / "resultados" / f"salida_literal_{nombre}_v1.txt").write_text(
        f"# {titulo}\n# Salida literal de la clave v9d (Andrew Beling), signo a signo, con transcripcion/decisiones.tsv aplicado.\n"
        "# renglón\tsignos copiados\ttexto que da la clave ([x?] = valor de un signo dudoso; [?] = signo sin valor en la clave)\n"
        + "\n".join(salida_lit) + "\n", encoding="utf-8")

if fallos:
    sys.exit("\n".join(fallos) + f"\n{len(fallos)} renglones no casan")
filas = ["signo\tvalor_v9d\t8may1675\t4jul1675"]
def orden(x):
    m = re.match(r"\d+", x)
    return (0, int(m.group(0)), x) if m else (1, 0, x)


for sg in sorted((x for x in signos if x), key=orden):
    base = sg.split("^")[0]
    v = aplicar.clave.get(sg, aplicar.clave.get(base, aplicar.clave.get("sg_" + base.lstrip("#").replace("sg_", "", 1), "(sin valor)")))
    filas.append(f"{sg}\t{v if v else '(nulo)'}\t{signos[sg]['8may1675']}\t{signos[sg]['4jul1675']}")
(RAIZ / "resultados" / "signos_v1.tsv").write_text("\n".join(filas) + "\n", encoding="utf-8")
L = sum(v["leidas"] for v in resumen.values())
T = sum(v["palabras"] for v in resumen.values())
resumen["total"] = {"palabras": T, "leidas": L, "huecos": T - L, "proporcion_leida": round(L / T, 4)}
(RAIZ / "resultados" / "recuento_v1.json").write_text(json.dumps(resumen, ensure_ascii=False, indent=1) + "\n", encoding="utf-8")
for k, v in resumen.items():
    print(k, {a: b for a, b in v.items() if a != "huecos_detalle"})
