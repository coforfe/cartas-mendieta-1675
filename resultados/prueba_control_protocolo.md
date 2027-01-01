# Prueba de control: escrita antes de ejecutarla (1-1-2027)

**Qué se prueba.** Si la clave v9d de `condestable1675` (Andrew Beling, Cyphersolver, commit 82c0fe3 del 27-12-2026), sin ningún cambio, da castellano en las dos cartas de Mendieta. Beling hizo la clave con otras cartas del mismo fondo (ninguna es de Mendieta: ver `datos/ajenos/condestable1675/profile.json`) y la cerró antes de que copiáramos estas. Para esa clave, las dos cartas son texto que no se usó para obtenerla.

**Límite, dicho antes.** Al copiar ya vimos que la salida se lee. Esta prueba no es ciega: mide cuánto mejor es la clave real que una tabla al azar con los mismos valores.

**Cómo.**
1. Modelo de letras del castellano de la época: trigramas de letras, sacados de textos que no son la cifra de Mendieta: la lectura de Beling de la carta del Condestable del 8-5-1675 (`reading/2414n089_reading_keyv9.md`, sin sus notas) y el texto en claro de las dos cartas de Mendieta.
2. Se aplica la clave a la copia de los signos (con `transcripcion/decisiones.tsv`) y se mide la media de log2 de la probabilidad de cada letra de la salida. Los signos sin valor no aportan letras.
3. **Control negativo:** 200 tablas barajadas (semilla 1675). Los valores se reparten al azar entre los signos de la misma clase de la clave: números, pares de letras, letras sueltas y palabras de código. Los signos con barra (`sg_*`) no se tocan.
4. **Control positivo:** el mismo modelo sobre la lectura de Beling de otra carta (2414n073), que no entra en el modelo.

**Qué contaría como éxito.** La clave real puntúa por encima de las 200 tablas barajadas, en las dos cartas por separado, y cerca del control positivo.

**Qué la refutaría.** Que alguna tabla barajada puntúe igual o más que la real en cualquiera de las dos cartas, o que la real quede lejos del control positivo (entonces la clave no sería la de estas cartas, o la copia estaría mal).

## Resultado (1-1-2027, después de escribir lo anterior)

`python3 -I analisis/prueba_control.py .` → [`prueba_control_v1.txt`](prueba_control_v1.txt).

| Texto | Letras | Clave real | Barajadas: mediana | Barajadas: máxima | Barajadas ≥ real |
|:---:|:---:|:---:|:---:|:---:|:---:|
| 8-5-1675 | 1.225 | −3,739 | −4,308 | −4,032 | 0 de 200 |
| 4-7-1675 | 1.660 | −3,823 | −4,302 | −4,058 | 0 de 200 |
| Control positivo (Beling, 2414n073) | — | −3,787 | — | — | — |

(bits por letra; más cerca de cero es más parecido al castellano del modelo)

Se cumple lo que contaba como éxito: la clave real supera a las 200 tablas en las dos cartas y queda al nivel del control positivo.

**Repetida el 1-1-2027**, tras los cuatro cambios de la copia de julio en `transcripcion/decisiones.tsv` (f. 274r, renglón 23, y f. 274v, renglones 1 y 14): 4-7-1675, 1.663 letras; clave real −3,829; barajadas, mediana −4,304 y máxima −4,060; 0 de 200. La carta de mayo no cambia. El archivo `prueba_control_v1.txt` ya da estas cifras; la tabla de arriba es la de la primera ejecución.
