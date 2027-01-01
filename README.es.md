# Dos cartas cifradas de José de Mendieta al duque de Villahermosa, Madrid, 8 de mayo y 4 de julio de 1675

[English version](README.md)

Biblioteca Nacional de España, **Mss/2414**, tomo 7 de la correspondencia del duque de Villahermosa:
- **n.º 88, ff. 267r-269r**, Madrid, 8 de mayo de 1675 ([visor](https://bnedigital.bne.es/bd/es/viewer?id=2b5b7bdd-08b6-420d-b885-c8aef73140c3&page=270), imágenes 270 derecha a 272 derecha);
- **n.º 90, ff. 273r-276v**, Madrid, 4 de julio de 1675 ([visor](https://bnedigital.bne.es/bd/es/viewer?id=2b5b7bdd-08b6-420d-b885-c8aef73140c3&page=276), imágenes 276 derecha a 280 izquierda; el f. 275 es una hoja en blanco).

**En breve.** Joseph de Mendieta escribe desde Madrid a «V.E.», un gobernador con un ejército en campaña. En la segunda carta se presenta como su agente en la corte («díxeles como agente de V.E.»). El principio y el final van en claro; el centro, en una cifra de letras, sílabas y palabras. Las dos cartas tratan de dinero. La de mayo, de las letras de cambio para los aliados (60.000 escudos para el príncipe de Orange, 85.000 para Dinamarca, 50.000 para los holandeses) y de los asientos de provisiones de 1674. La de julio, de las letras que «havían salido inciertas», de las gestiones ante el presidente de Hacienda, don Pedro Coloma y el Consejo de Estado, y de la falta de dinero en Madrid: hay que asistir a la vez a Flandes, a Cataluña, a Mesina, a la casa del rey y al sitio de Orán. Los papeles no llevan descifrado y no lo hemos encontrado. Aquí se leen con **una clave que ya existía y que no se había aplicado a estas cartas**: la clave v9d de `condestable1675`, que Andrew Beling reconstruyó en Cyphersolver a partir de las cartas del condestable de Castilla al mismo duque. **No se ha cambiado ni añadido ningún valor.**

## Qué está comprobado y qué no

- **Comprobado:** **580 de las 710 palabras cifradas (81,7 %)** se leen tal como las da la clave: 232 de 289 en la carta de mayo (80,3 %) y 348 de 421 en la de julio (82,7 %). El recuento lo hace `analisis/lectura.py`, que además coteja cada renglón de la lectura, letra a letra, con la salida literal de la clave, y se para si alguno no casa. Una letra suplida, dudosa o distinta de la que da la clave convierte toda su palabra en hueco. El texto en claro no se cuenta. Ver [`resultados/recuento_v1.json`](resultados/recuento_v1.json).
- **Comprobado, con control:** la clave la cerró Beling el 27 de diciembre de 2026 (Cyphersolver, commit `82c0fe3`) con otras cartas del fondo; ninguna es de Mendieta. Para esa clave, estas dos cartas son texto nuevo. Con un modelo de letras del castellano de la época, la salida de la clave real puntúa −3,74 y −3,82 bits por letra, al nivel de una lectura de Beling de otra carta (−3,79). La mejor de 200 tablas barajadas llega a −4,03. Ninguna iguala a la real. Protocolo escrito antes de ejecutarla y resultado: [`resultados/prueba_control_protocolo.md`](resultados/prueba_control_protocolo.md).
- **Sin leer:** 130 palabras. 95 están en renglones que acaban tapados por el pliegue de la encuadernación, sobre todo en las caras de la izquierda (f. 267v, 268v, 273v, 274v). Las demás llevan un signo que no está en la clave de Beling o es dudoso, o son descuidos del que cifró: la cifra da *teler* por *tener*, *mayoles* por *mayores*, *penderar* por *ponderar*, *encrivía* por *escrivía*. Todas cuentan como huecos.
- **Inferido:** el destinatario es el duque de Villahermosa, gobernador de los Países Bajos españoles. Se deduce del tomo, de la fecha y del asunto; las cartas no lo nombran.
- **NO VERIFICADO:** ningún experto ha revisado la lectura. Los signos los copió una sola vez un modelo de IA (Claude), desde las imágenes en línea de la Biblioteca. Los cambios hechos tras volver a mirar la imagen están, con su motivo, en [`transcripcion/decisiones.tsv`](transcripcion/decisiones.tsv).
- No hemos encontrado ninguna lectura anterior de estas cartas.

## Lectura de la cifra

`[palabra]` es una palabra con alguna letra suplida, dudosa o distinta de la que da la clave; `[...]`, una palabra sin leer, y `[... 2]`, dos; `⟨?⟩`, un signo de valor o extensión desconocidos, y `⟨·?⟩`, un signo dudoso que la clave da como nulo. Lo que va entre «» está en claro en el original. La ortografía es la de la cifra (*hazienda, hera, consigiente, tamvién, canpaña, aogos, corespondiente*; *Condeestable*, porque la cifra escribe *conde* con un signo y *estable* aparte). Son nuestras la puntuación, las mayúsculas, los acentos, u/v y la división en palabras. Renglón a renglón: [`resultados/lectura_8may1675_v1.txt`](resultados/lectura_8may1675_v1.txt) y [`resultados/lectura_4jul1675_v1.txt`](resultados/lectura_4jul1675_v1.txt).

### 8 de mayo de 1675

> «Señor. Por el papel del S.r D.n Antonio de S.n Juan (que original remití a V.E. el Correo passado) reconocerá V.E.» ⟨·?⟩ las letras «que quedaban pendientes para que fuessen con la Carta de oy» [e] que son la de «18» mil escudos a cumplimiento de los «60» mil para el príncipe de Orange, la de «85» mil para Dinamarca y la de «50» mil escudos para holandeses, que todas inportan «153» mil escu[dos] «haviendo solicitado su remision todos estos dias concurri anoche en casa del Presid.te de Hazienda, y me dio palabra como D.n Pedro Gil de Alfaro de que» con las cartas de oy hiría letra de «200» mil escudos en el [correspondiente] de [Francisco] [Centani] «que olgaré sea assi para que se logr[en] mis passos. El Condestable mi S.r me ha (ase)gurado» haver [visto] en la junta unos [efectos] prontos [que] se pueden [tener] por [dinero] en tabla de «400» [mil] reales de a [ocho] [beneficiados] y [asegurados] por el [Conde de] Medellín; por esta [cantidad] se a de [entregar] al [presidente] de Hazienda, [se] a [ofrecido] [cone] por [cubrir] enteramente el [asiento] de este que no para [...] sino [... 2] [...] esto está [resuelto] ya, y al cuydado de el [Condeestable] mi señor [apoyado], ⟨·?⟩ con que devo creher no habrá en ello [falencia] «para mis diligencias lo pueden adelantar, no descansaré ning.º»
>
> «En la Relacion, que puse en manos de V.E. el Correo pass[ado]» de los asientos de provisiones [del] año de «1674», que llegan las pagas hasta junio de este presente, he reparado que se están deviendo [...] mil [...] escudos, y haviendo hecho diligencia de saver si de esta cantidad están [cubiertos] los asentistas de [as] «me han asegurado» ⟨·?⟩ el presidente de Hazienda y su secretario está lo ya enteramente, con que parece se les deve pedir a su ⟨?⟩ corespondiente [... 2] [esta] satisfacción o instrumentos vastantes por [donde] conste no están sa[tisfechos], pues [con] ellos podré solicitar [as] el [efecto] de esta cantidad ⟨·?⟩ «en que V.E. man[dará] se me adbierta lo que combiniere.»
>
> «No puedo omitir el decir a» [...] la [complacencia] que [reconozco] en [el] Condeestable mi señor de ver los despachos, [discursos] y [disposiciones] de V.E., y [lo] ⟨·?⟩ vien que parecen en ⟨?⟩ el Conde; «y aseguro a V.E. que está» el Condeestable mi señor «con la m.or estimacion que puedo ponderar del gran celo y applicacion de V.E. y con toda satisfaccion» [de] la claridad y modo con que V.E. representa su estado, y si, [como] V.E. dice, se huviera experimentado esto en lo pasado, muy diferente le tuviéramos oy, pues huvo [mayores] medios y [disposiciones] para [ello] ⟨?⟩. «Gu.e Dios a V.E. como he menester. Madrid 8 de Mayo 1675. Señor B.L.P. de V.E. Joseph de Mendieta»

### 4 de julio de 1675

> «Señor. Luego que recivi la carta de V.E. de 12 del passado, y la copia de lo que V.E. escrive» ⟨·?⟩ al presidente de Hazienda, [re] que presente al ⟨?⟩ Condeestable mi señor el estado tan lastimoso en que V.E. se halla, [va] de [medios] para poderse mantener en canpaña y asistir a tanta [inmensidad] de gastos como [tiene] V.E. sobre sus ombros, y que no hera servici[o] de el rey que para [...] público [... 2] havían enviado a V.E. un millón y «600» [mil] [escudos] ⟨?⟩ [liquidando] todas [aques] letras havían ⟨?⟩ salido [inciertas]; que yo no sentía que ⟨?⟩ en esto me [engañase] el presidente de ⟨?⟩ sino que engañase [el] rey, a V.E., a la [junta], al Consejo de [Estado] y por consigiente ⟨?⟩ servicio de el [rey], que hera sobre [...] recahía todo. La ⟨?⟩ misma [insinuación] hice a Don [Pedro] ⟨?⟩ Coloma, que todavía ⟨?⟩ se havían puesto [en] claro los despachos [de] V.E., y viendo la [copia] de lo que V.E. [escrive] al presidente, se [lamentó] mucho, [compadeciéndose] de lo que [está] ⟨·?⟩ sucediendo con [las] letras. ⟨?⟩ Díxeles como agente de V.E. no podía dexar de suplicarle reciviese la copia para manifestarla en el consejo de Estado: quedóse con [ella] y me ofreció la [leería] a la letra en el Consejo. ⟨·?⟩ ⟨·?⟩ Tamvién estuve con el presidente y le dixe lo mismo, a[ñadiendo] que no podía dexar de dar cuenta a todos estos señores de lo que V.E. en[crivía] y quexarme de su [...] ⟨·?⟩; concedióme la [razón] de V.E. y en mi presencia dió «200» para [...] [presto] a Don [Alonso] de ⟨?⟩ [Agilarrondo] ⟨?⟩ [como] no [executaron]. Ha hecho esto mucho ⟨?⟩ [ruido]; llamóse en la [junta] al [presidente], y haviéndole [manifestado] lo que V.E. [escrive] sobre las [letras] y falta de [medios], resultó de esta [diligencia] haverse ⟨?⟩ ajustado ayer [con] la casa de [... 2] dos mil escudos ⟨?⟩ seis pagas [...] ⟨?⟩ [otras] van [con] este ⟨?⟩, y se a detenido ⟨?⟩ [hasta] oy por esta [razón]. ⟨·?⟩ Ya veo, señor, ⟨?⟩ los enpeños de [V.E.] y para tanto como se [ofrece] en una [campaña] y [no] [... 2] ⟨·?⟩ que ocuren; no es nada esto, pero aseguro a V.E. que [estarn] estrecho todo y se padecen tantos aogos cuanto no es posible [penderar], pues, siendo preciso a un tienpo ⟨·?⟩ asistir a V.E., a Cataluña, a Mecina y al gasto tan considerable de la casa de el rey, se ha ofrecido aora otro nuevo gasto con el sitio de Orán a que acudir. ⟨·?⟩ Suplico a V.E. crea que en este punto de la [asistencia] no omito paso ni diligencia que pueda conducir [el] [servicio] de V.E. ⟨?⟩ y puedo [asegurar] con toda verdad ⟨?⟩ en esta materia no [tiene] Don Pedro [Coloma] más anticipadas [noticias] que yo ⟨·?⟩ ⟨·?⟩ ⟨?⟩. «Mucho se ha estimado aquí la res[oluci]on de V.E. en ponerse en Campaña, y se espera la ha de tener V.E. mui feli[z]. Dios se la dé a V.E. con mu[chos] dichossos sucessos, y los dilatad[os] años de vida que puede, y yo he menester. Madrid 4 de Julio [1675, en el pliegue]. Señor B.L.P. de V.E. Joseph de Mendieta»

## La clave

Es la cifra del condestable de Castilla en sus cartas a Villahermosa, tal como la dejó Beling en `verification/key_v9d.tsv` (explicación en `verification/KEY_V9D.md`, en su carpeta de Cyphersolver). Mezcla cuatro clases de signos:
- **números**: letras (*17 a, 10 s, 24 f, 26 b*), sílabas (*36 de, 38 do, 40 ca, 75 ta, 78 to*) y palabras (*120 V.E., 89 hazienda, 94 materia, 20: Don*);
- **pares de letras**, que dan la sílaba al revés: *ar la, an ra, am pa, ad sa, ol no, or lo, ed se, ep me, id si, ip mi*; y *en re, eb en, et es*;
- **letras sueltas** con otro valor: *y s, v y, f que, p a, d m, l e, c n, m c, z r, x t, e l*; la *t* es nula;
- **palabras de código**: *tres conde, tris consejo, tros cuydado, bon asistencias, nen despacho; uy por, uuy lla*.

En estas dos cartas salen 152 signos distintos y 1.746 en total. El cuadro con cada signo, su valor en la clave v9d y cuántas veces sale en cada carta está en [`resultados/signos_v1.tsv`](resultados/signos_v1.tsv).

**Signos que la clave v9d no tiene.** Se cuentan como huecos. Para cada uno se apunta lo que sugiere el sentido, pero **no se usa**:
- **ɕ** (una c con cola, `X2`): 4 veces en la carta de julio. En tres lugares el sentido pide *e* (*tien[e], inci[e]rtas, corri[e]se*); el cuarto (f. 273r, renglón 20) está junto a un signo ilegible.
- **`X`**: 2 veces en la de mayo, siempre en *disposi[ci]ones*.
- **`tt`, `666`, `P`, `X3`** y el signo grande en forma de D (`sg_bigD`): una o dos veces cada uno.
- **Una marca sobre las cifras en claro** (*400*, *600*), quizá *mil*.
- **El signo «(»**, que Beling da como *e*, pide *n* en dos lugares (*Alo[n]so, co[n] este*). Se dejan como huecos.

## Cómo se hizo

1. Se leyó la carpeta entera de Beling en Cyphersolver (707 archivos): ninguna de sus cartas es de Mendieta, y la clave más reciente es la v9d. Se comprobó también que nadie tenía estas cartas en Cyphersolver (avisos, peticiones de cambio, `targets/` y `research/`).
2. Copia a mano de los signos en el visor de la Biblioteca: [`transcripcion/carta_8may1675_v1.txt`](transcripcion/carta_8may1675_v1.txt) (91 renglones con cifra) y [`transcripcion/carta_4jul1675_v1.txt`](transcripcion/carta_4jul1675_v1.txt) (116). Lo que se cambió tras volver a mirar la imagen, siempre por la forma del signo y con su motivo: [`transcripcion/decisiones.tsv`](transcripcion/decisiones.tsv).
3. La clave v9d, aplicada sin cambios (`analisis/aplicar.py`). Salida literal, signo a signo: [`resultados/salida_literal_8may1675_v1.txt`](resultados/salida_literal_8may1675_v1.txt) y [`resultados/salida_literal_4jul1675_v1.txt`](resultados/salida_literal_4jul1675_v1.txt).
4. Lectura palabra a palabra, cotejo letra a letra con la salida y recuento (`analisis/lectura.py`). Copia, salida y lectura juntas: [`resultados/linea_a_linea_8may1675_v1.txt`](resultados/linea_a_linea_8may1675_v1.txt) y [`resultados/linea_a_linea_4jul1675_v1.txt`](resultados/linea_a_linea_4jul1675_v1.txt).
5. Prueba de control con 200 tablas barajadas (`analisis/prueba_control.py`).

Los programas se ejecutan con `python3 -I analisis/<programa>.py .`. Necesitan la carpeta `targets/condestable1675` de Cyphersolver (commit `82c0fe3`) copiada en `datos/ajenos/condestable1675/`, que no se incluye aquí.

## Lo que queda abierto

- **El pliegue.** Los finales de renglón de las caras de la izquierda necesitan el volumen o una imagen nueva. Desde aquí no se puede avanzar.
- **Los signos sin valor.** Otras cartas cifradas del mismo fondo pueden confirmar ɕ = *e* y `X` = *ci*. Si se confirman, se añaden aparte y se prueban en texto que no sirvió para proponerlos.
- **Una segunda copia** hecha por otra persona, a ciegas, diría cuántos signos dudosos quedan.

## Contexto

En 1675 seguía la guerra de Holanda. España era aliada de las Provincias Unidas, de Dinamarca y del Emperador, y tenía que pagar subsidios. Mesina, en Sicilia, se había sublevado en 1674, y Francia atacaba también por Cataluña. Don Pedro Coloma era secretario del Consejo de Estado. Esto es historia general y aquí no se ha comprobado con otras fuentes.

## Créditos

- Documentos: Biblioteca Nacional de España, Mss/2414. Las imágenes se vieron en su visor en línea; no se reproducen aquí.
- Clave v9d de `condestable1675`: **Andrew Beling**, en [Cyphersolver](https://github.com/dbourdeau/cyphersolver) (`targets/condestable1675`, commit `82c0fe3`, 27 de diciembre de 2026). El modelo de letras de la prueba de control usa sus lecturas de las cartas 2414n089 y 2414n073.
- Trabajo de coforfe con ayuda de Claude (Anthropic). Enviado a Cyphersolver: [aviso #5925](https://github.com/dbourdeau/cyphersolver/issues/5925).
- Licencia: código, MIT ([LICENSE](LICENSE)); textos, transcripciones y tablas, CC BY 4.0 ([LICENSE-CC-BY-4.0.md](LICENSE-CC-BY-4.0.md)).
- Otras cartas de la serie: [cartas-cifradas](https://github.com/coforfe/cartas-cifradas).
