"""Aplica la clave v9d de condestable1675 (Andrew Beling) a una copia de Mendieta.

Uso: python3 -I analisis/aplicar.py . transcripcion/carta_8may1675_v1.txt [clave_extra.tsv]
Solo lee archivos locales. Escribe en pantalla, renglón a renglón:
  signos copiados  ->  texto que da la clave ([?] = signo sin valor o dudoso).
"""
import re
import sys
from pathlib import Path

raiz = Path(sys.argv[1]) if __name__ == "__main__" else Path(".")
copia = raiz / sys.argv[2] if __name__ == "__main__" else None
extra = raiz / sys.argv[3] if __name__ == "__main__" and len(sys.argv) > 3 else None


def leer_clave(ruta):
    clave = {}
    for linea in ruta.read_text(encoding="utf-8").splitlines():
        if not linea or linea.startswith("#"):
            continue
        partes = linea.split("\t")
        signo = partes[0].strip()
        valor = partes[1].strip() if len(partes) > 1 else ""
        clave[signo] = valor
    return clave


clave = leer_clave(raiz / "datos/ajenos/condestable1675/verification/key_v9d.tsv")
if extra and extra.is_file():
    clave.update(leer_clave(extra))


def trozos(texto):
    """Separa texto en claro «…» de signos."""
    salida = []
    for m in re.finditer(r"«([^»]*)»|(\S+)", texto):
        if m.group(1) is not None:
            salida.append(("claro", m.group(1)))
        else:
            salida.append(("signo", m.group(2)))
    return salida


def valor(signo):
    if signo in clave:
        return clave[signo]
    limpio = signo.strip(".,;:")
    if limpio in ("", "?"):  # puntuación suelta, o «?» que marca dudosa la cifra en claro anterior
        return ""
    dudoso = limpio.endswith("?") or "…" in limpio
    limpio = limpio.rstrip("?").rstrip("…")
    limpio = re.sub(r"\^.*$", "", limpio)
    if limpio.startswith("sg_") or limpio.startswith("#"):
        nombre = "sg_" + limpio.lstrip("#").replace("sg_", "", 1)
        v = clave.get(nombre)
    else:
        v = clave.get(limpio)
    if v is None:
        return "[?]"
    if dudoso:
        return "[" + (v or "·") + "?]"
    return v


def decisiones(nombre_copia):
    """Cambios decididos tras volver a mirar la imagen: {ref: [(antes, despues)]}."""
    d = {}
    ruta = raiz / "transcripcion/decisiones.tsv"
    if not ruta.exists():
        return d
    for l in ruta.read_text(encoding="utf-8").splitlines():
        if not l or l.startswith("#"):
            continue
        carta, ref, antes, despues, _ = l.split("\t")
        if carta in nombre_copia:
            d.setdefault(ref, []).append((antes, despues))
    return d


def lineas(ruta):
    """Renglones de la copia con las decisiones aplicadas: [(ref, texto)]."""
    dec = decisiones(ruta.name)
    salida = []
    for linea in ruta.read_text(encoding="utf-8").splitlines():
        if not linea or linea.startswith("#"):
            continue
        ref, _, resto = linea.partition("\t")
        toks = resto.split(" ")
        for antes, despues in dec.get(ref, []):
            toks[toks.index(antes)] = despues
        salida.append((ref, " ".join(toks)))
    return salida


def salida(resto):
    """Texto que da la clave para un renglón (el claro va entre «»)."""
    partes = []
    for tipo, t in trozos(resto):
        partes.append("«" + t + "»" if tipo == "claro" else valor(t))
    return "".join(partes)


for ref, resto in (lineas(copia) if __name__ == "__main__" else []):
    print(f"{ref}\t{resto}\n\t-> {salida(resto)}")
