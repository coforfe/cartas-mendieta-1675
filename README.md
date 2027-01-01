# Two cipher letters from José de Mendieta to the Duke of Villahermosa, Madrid, 8 May and 4 July 1675

[Versión en español](README.es.md)

Biblioteca Nacional de España, **Mss/2414**, volume 7 of the correspondence of the Duke of Villahermosa:
- **no. 88, ff. 267r-269r**, Madrid, 8 May 1675 ([viewer](https://bnedigital.bne.es/bd/es/viewer?id=2b5b7bdd-08b6-420d-b885-c8aef73140c3&page=270), images 270 right to 272 right);
- **no. 90, ff. 273r-276v**, Madrid, 4 July 1675 ([viewer](https://bnedigital.bne.es/bd/es/viewer?id=2b5b7bdd-08b6-420d-b885-c8aef73140c3&page=276), images 276 right to 280 left; f. 275 is a blank leaf).

**In short.** Joseph de Mendieta writes from Madrid to "V.E." (Your Excellency), a governor with an army in the field. In the second letter he calls himself his agent at court ("I told them, as V.E.'s agent…"). The opening and the close are in clear; the middle is in a cipher of letters, syllables and words. Both letters are about money. The May letter deals with the bills of exchange for the allies (60,000 escudos for the Prince of Orange, 85,000 for Denmark, 50,000 for the Dutch) and with the supply contracts of 1674. The July letter deals with bills that "had turned out uncertain", with Mendieta's approaches to the President of the Council of Finance, Don Pedro Coloma and the Council of State, and with the lack of money in Madrid: Flanders, Catalonia, Messina, the king's household and the siege of Oran all have to be paid for at once. The papers carry no decipherment and we have not found one. They are read here with **a key that already existed and had not been applied to these letters**: key v9d of `condestable1675`, which Andrew Beling rebuilt on Cyphersolver from the Constable of Castile's letters to the same duke. **No value has been changed or added.**

## What is checked and what is not

- **Checked:** **582 of the 709 cipher words (82.1%)** read exactly as the key gives them: 232 of 289 in the May letter (80.3%) and 350 of 420 in the July letter (83.3%). The count is made by `analisis/lectura.py`, which also checks every line of the reading, letter by letter, against the literal output of the key and stops if any line does not match. A supplied or doubtful letter, or one that differs from the key's, makes its whole word a hole. Clear text is not counted. See [`resultados/recuento_v1.json`](resultados/recuento_v1.json).
- **Checked, with a control:** Beling closed the key on 27 December 2026 (Cyphersolver, commit `82c0fe3`) from other letters of the collection; none is Mendieta's. For that key, these two letters are new text. Under a letter model of period Spanish, the output of the real key scores −3.74 and −3.83 bits per letter, level with one of Beling's readings of another letter (−3.79). The best of 200 shuffled tables reaches −4.03. None equals the real key. Protocol written before running it, and result: [`resultados/prueba_control_protocolo.md`](resultados/prueba_control_protocolo.md) (in Spanish).
- **Unread:** 127 words. 93 are on lines whose ends are hidden in the gutter of the binding, mostly on left-hand pages (ff. 267v, 268v, 273v, 274v). The others hold a sign that is not in Beling's key or is doubtful, or are slips of the encipherer: the cipher gives *teler* for *tener*, *mayoles* for *mayores*, *penderar* for *ponderar*, *encrivía* for *escrivía*. All count as holes.
- **Revised on 1 January 2027, prompted by another letter.** Francisco de Borja's letter to the Duke of 3 July 1675, in another cipher ([reading](https://github.com/coforfe/cartas-borja-1675/blob/main/resultados/lectura_1675-07-03.md), in Spanish), tells the same events as Mendieta's July letter. So two places were looked at again on the image. The decision went by the shape of the signs alone, compared with other places in the same hand:
  - f. 274v, line 14: the doubtful sign is an *r* (= *z*), not a 2, and the last sign is *il* (= *ni*), not a 2 cut by the gutter. It reads «la casa de Zentani»: one word read where there were two unread. The May letter spells the same name, «[Centani]», with the same ending (75 *il*).
  - f. 274r, last line: «7 en od» gives «preso» whole. The first sign of f. 274v is crossed by a stroke and has no value, so the reading «[presto]» is dropped. The sign before it lies under the Library's watermark, and «[poner]» stays a hole.
  - In all, 2 more words read, 3 fewer holes and one word fewer in the total. The changes are in [`transcripcion/decisiones.tsv`](transcripcion/decisiones.tsv).
- **Inferred:** the addressee is the Duke of Villahermosa, governor of the Spanish Netherlands. This follows from the volume, the date and the subject; the letters do not name him.
- **NOT VERIFIED:** no expert has checked the reading. The signs were copied once, by an AI model (Claude), from the Library's online images. Changes made after looking at the image again are listed, with their reasons, in [`transcripcion/decisiones.tsv`](transcripcion/decisiones.tsv).
- We have found no earlier reading of these letters.

## English translation

Words in brackets are holes in the reading (see the Spanish page for the reading itself); *[...]* marks words left unread. Text in clear in the original is in italics. The translation follows the reading closely and keeps its gaps.

### 8 May 1675

> *Sir. From the paper of Señor Don Antonio de San Juan (the original of which I sent to V.E. by the last post) V.E. will see* the bills *that remained pending, to go with today's letter*, which are that of *18* thousand escudos to make up the *60* thousand for the Prince of Orange, that of *85* thousand for Denmark and that of *50* thousand escudos for the Dutch, which together amount to *153* thousand [escudos]. *Having pressed for their dispatch all these days, I called last night at the house of the President of Finance, and he gave me his word, as did Don Pedro Gil de Alfaro, that* with today's letters a bill of exchange for *200* thousand escudos would go on the [correspondent] of [Francisco Centani], *which I shall be glad of, so that my efforts succeed. The Constable my lord has assured me* that he [saw] in the Junta some ready [funds] [that] can be [had] for [cash] in a table of *400* [thousand] reales of [eight], [assigned] and [secured] by the [Count of] Medellín; for this [amount], which is to be [delivered] to the [President] of Finance, he has [offered] [...] to [cover] entirely the [contract] of this [...] this is [settled] already, and in the care of the [Constable] my lord, [supported], so that I must believe there will be no [failure] in it, *as far as my diligence can advance it; I shall not rest at all.*
>
> *In the Statement I put in V.E.'s hands by the last post* of the supply contracts [of the] year *1674*, by which the payments run until June of this year, I have noticed that [...] thousand [...] escudos are owed, and having enquired whether the contractors are [covered] for this amount, *they have assured me* the President of Finance and his secretary [...] it entirely, so that it seems their correspondent should be asked for [...] [this] satisfaction, or sufficient instruments [whereby] it may appear that they are not [satisfied], since [with] them I shall be able to press for the [effect] of this amount, *about which V.E. will order that I be told what is fitting.*
>
> *I cannot omit telling* [...] the [satisfaction] that I [see] in [the] Constable my lord at seeing V.E.'s dispatches, [discourses] and [dispositions], and how well they seem to the Count; *and I assure V.E. that* the Constable my lord *is, with the greatest esteem I can express, of V.E.'s great zeal and application, and with entire satisfaction* at the clarity and manner in which V.E. sets out his state; and if, [as] V.E. says, this had been tried in the past, we should have it very different today, for there were [greater] means and [dispositions] for [it]. *God keep V.E. as I need. Madrid, 8 May 1675. Sir, your hand is kissed by V.E.'s Joseph de Mendieta.*

### 4 July 1675

> *Sir. As soon as I received V.E.'s letter of the 12th of last month, and the copy of what V.E. writes* to the President of Finance, [...] that he should lay before the Constable my lord the pitiful state in which V.E. finds himself, [short] of [means] to keep himself in the field and to meet so great an [immensity] of expenses as V.E. [has] on his shoulders, and that it was not in the king's service that [...] public [...] a million and *600* [thousand] [escudos] had been sent to V.E., [since on settling] all [those] bills had turned out [uncertain]; that I did not feel that in this the President was [deceiving] me, but that he was deceiving [the] king, V.E., the [Junta], the Council of [State] and consequently the service of the [king], on which everything fell. The same [suggestion] I made to Don [Pedro] Coloma, who had not yet had V.E.'s dispatches put [in] clear, and seeing the [copy] of what V.E. [writes] to the President, he [lamented] greatly, [sympathising] with what [is] happening with [the] bills. I told them that as V.E.'s agent I could not fail to beg him to receive the copy in order to show it in the Council of State: he kept [it] and promised me he would read it word for word in the Council. I was also with the President and told him the same, [adding] that I could not fail to give account to all these gentlemen of what V.E. [wrote], and to complain of his [...]; he granted that V.E. was [right], and in my presence gave *200* for [putting] Don [Alonso] de [Agilarrondo] under arrest, [as] they did not [execute] them. This has made much [noise]; the [President] was called to the [Junta], and having [shown] him what V.E. [writes] about the [bills] and the lack of [means], the result of this [diligence] was that yesterday [with] the house of Zentani two thousand escudos [...] six payments [...] were settled; [others] go [with] this, and it has been held back [until] today for this [reason]. I well see, sir, the commitments of [V.E.], and for all that [arises] in a [campaign] and [...] that happen; this is nothing, but I assure V.E. that [...] everything is in straits, and there is more distress than can be [expressed], for, being obliged at one time to assist V.E., Catalonia, Messina and the very considerable expense of the king's household, there has now arisen another new expense with the siege of Oran, which must be met. I beg V.E. to believe that in this matter of [assistance] I omit no step or diligence that may lead to V.E.'s [service], and I can [assure] in all truth that in this matter Don Pedro [Coloma] has no earlier [news] than I do. *V.E.'s resolution to take the field has been much esteemed here, and it is hoped V.E. will have a very happy one. May God give it to V.E. with many fortunate successes, and the long years of life he can, and I need. Madrid, 4 July [1675, in the gutter]. Sir, your hand is kissed by V.E.'s Joseph de Mendieta.*

## The key

It is the Constable of Castile's cipher in his letters to Villahermosa, as Beling left it in `verification/key_v9d.tsv` (explained in `verification/KEY_V9D.md`, in his Cyphersolver folder). It mixes four kinds of sign:
- **numbers**: letters (*17 a, 10 s, 24 f, 26 b*), syllables (*36 de, 38 do, 40 ca, 75 ta, 78 to*) and words (*120 V.E., 89 hazienda, 94 materia, 20: Don*);
- **letter pairs** that give the syllable reversed: *ar la, an ra, am pa, ad sa, ol no, or lo, ed se, ep me, id si, ip mi*; and *en re, eb en, et es*;
- **single letters** with another value: *y s, v y, f que, p a, d m, l e, c n, m c, z r, x t, e l*; *t* is a null;
- **code words**: *tres conde, tris consejo, tros cuydado, bon asistencias, nen despacho; uy por, uuy lla*.

These two letters use 152 different signs, 1,746 in all. The table with every sign, its value in key v9d and how often it occurs in each letter is [`resultados/signos_v1.tsv`](resultados/signos_v1.tsv).

**Signs that key v9d lacks.** They count as holes. For each, what the sense suggests is noted, but **not used**:
- **ɕ** (a c with a tail, `X2`): 4 times in the July letter. In three places the sense wants *e* (*tien[e], inci[e]rtas, corri[e]se*); the fourth (f. 273r, line 20) is next to an illegible sign.
- **`X`**: twice in the May letter, both in *disposi[ci]ones*.
- **`tt`, `666`, `P`, `X3`** and the large D-shaped sign (`sg_bigD`): once or twice each.
- **A mark over clear numbers** (*400*, *600*), perhaps *mil* (thousand).
- **The sign "("**, which Beling gives as *e*, needs *n* in two places (*Alo[n]so, co[n] este*). Both are left as holes.

## How it was done

1. Beling's whole Cyphersolver folder (707 files) was read: none of his letters is Mendieta's, and the latest key is v9d. We also checked that nobody had these letters on Cyphersolver (issues, pull requests, `targets/` and `research/`).
2. The signs were copied by hand in the Library's viewer: [`transcripcion/carta_8may1675_v1.txt`](transcripcion/carta_8may1675_v1.txt) (91 cipher lines) and [`transcripcion/carta_4jul1675_v1.txt`](transcripcion/carta_4jul1675_v1.txt) (116). What was changed after looking at the image again, always by the shape of the sign and with its reason: [`transcripcion/decisiones.tsv`](transcripcion/decisiones.tsv).
3. Key v9d, applied unchanged (`analisis/aplicar.py`). Literal output, sign by sign: [`resultados/salida_literal_8may1675_v1.txt`](resultados/salida_literal_8may1675_v1.txt) and [`resultados/salida_literal_4jul1675_v1.txt`](resultados/salida_literal_4jul1675_v1.txt).
4. Word-by-word reading, letter-by-letter check against the output, and count (`analisis/lectura.py`). Copy, output and reading together: [`resultados/linea_a_linea_8may1675_v1.txt`](resultados/linea_a_linea_8may1675_v1.txt) and [`resultados/linea_a_linea_4jul1675_v1.txt`](resultados/linea_a_linea_4jul1675_v1.txt).
5. Control test with 200 shuffled tables (`analisis/prueba_control.py`).

Scripts run with `python3 -I analisis/<script>.py .`. They need Cyphersolver's `targets/condestable1675` folder (commit `82c0fe3`) copied into `datos/ajenos/condestable1675/`, which is not included here.

## What remains open

- **The gutter.** The line ends on the left-hand pages need the volume itself or a new image. This work is blocked from here.
- **The unvalued signs.** Other cipher letters of the same collection may confirm ɕ = *e* and `X` = *ci*. If they do, the values will be added separately and tested on text that was not used to propose them.
- **A second copy**, made blind by someone else, would show how many doubtful signs remain.

## Context

In 1675 the Franco-Dutch War was still going on. Spain was allied with the Dutch Republic, Denmark and the Emperor, and had subsidies to pay. Messina, in Sicily, had risen in 1674, and France was also attacking through Catalonia. Don Pedro Coloma was secretary of the Council of State. This is general history and has not been checked against other sources here. Borja's letter of 3 July 1675 tells the same events as Mendieta's: the President of Finance called to the Junta over the bills, a bill in several instalments that holds up the post, the siege of Oran, «a certain Orondo» put in prison, and Zentani. That «Orondo» is Mendieta's Alonso de «Agilarrondo», and Zentani the financier Francisco Centani, is inferred.

## Credits

- Documents: Biblioteca Nacional de España, Mss/2414. The images were seen in its online viewer; they are not reproduced here.
- Key v9d of `condestable1675`: **Andrew Beling**, in [Cyphersolver](https://github.com/dbourdeau/cyphersolver) (`targets/condestable1675`, commit `82c0fe3`, 27 December 2026). The letter model of the control test uses his readings of letters 2414n089 and 2414n073.
- The lead for the revision of 1 January 2027 comes from our reading of Borja's letter of 3 July 1675 ([cartas-borja-1675](https://github.com/coforfe/cartas-borja-1675), [issue #5926](https://github.com/dbourdeau/cyphersolver/issues/5926)).
- Work by coforfe with the help of Claude (Anthropic). Sent to Cyphersolver: [issue #5925](https://github.com/dbourdeau/cyphersolver/issues/5925).
- Licence: code, MIT ([LICENSE](LICENSE)); texts, transcriptions and tables, CC BY 4.0 ([LICENSE-CC-BY-4.0.md](LICENSE-CC-BY-4.0.md)).
- Other letters in the series: [cartas-cifradas](https://github.com/coforfe/cartas-cifradas).
