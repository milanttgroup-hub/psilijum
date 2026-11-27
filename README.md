# Psilijum.rs – demo niša sajta

Statičan sajt (bez CMS-a) o psilijumu i Beyond organskom psilijumu: naslovna + 5 stranica sa receptima.

```
index.html                         naslovna (hero, o proizvodu sa infografikama, upotreba, recepti, video, utisci, FAQ)
recepti/<slug>/index.html          5 recepata, svaki na svojoj adresi, sa Recipe schemom
img/                               WebP slike (hero, naslovne slike recepata, pakovanja 50 g i 100 g)
src/build.py                       GENERATOR – svi tekstovi, recepti, FAQ i recenzije su ovde
src/art/art.py                     generator ilustracija (hero i naslovne slike recepata)
sitemap.xml, robots.txt
```

Izmene: promenite podatke u `src/build.py`, pa pokrenite `python3 src/build.py`.

## Status: DEMO
- Sve stranice imaju `noindex` i traku „DEMO“.
- Nutritivne i zdravstvene tvrdnje čekaju proveru nutricioniste.
- Recenzije su označeni primeri („PRIMER“) – pre objave zameniti stvarnim recenzijama uz saglasnost kupaca.
- Recepti 2–5 su demo recepti; recept 1 i video su sa stranice proizvoda Beyond.

## Za proveru nutricioniste
- Pakovanje navodi „visok sadržaj vlakana (94 %)“, a nutritivna deklaracija 87,8 g vlakana na 100 g.
- Energetska vrednost: 776 kJ odgovara oko 185 kcal, a deklaracija navodi 193 kcal.
- Poređenje vlakana sa chia, lanom, ovsenim mekinjama i integralnim hlebom su približne vrednosti.

Lighthouse (mobilni, bez noindex): 100 · 100 · 100 · 100.
