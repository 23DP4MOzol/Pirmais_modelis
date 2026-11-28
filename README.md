# Pirmais modelis no nulles

Projekts prognozē pingvīna sugu (**Adelie**, **Chinstrap** vai **Gentoo**)
pēc tā knābja, spuras, svara un dzimuma.

Dati: Palmer Penguins, 344 pingvīni no Antarktīdas (avots: `dati/AVOTS.txt`).

## Ko projekts dara

1. `01_tirisana.py` nolasa oriģinālos datus no `dati/penguins.csv`, izmet
   rindas ar trūkstošām vērtībām un saglabā iztīrītos datus `tirs.csv`.
   Oriģinālais fails netiek mainīts.
2. `02_modelis.py` nolasa `tirs.csv`, apmāca lēmumu koku un izvada
   precizitāti, bāzes līniju un divas svarīgākās kolonnas.
3. `rezultati.md` satur rezultātu skaidrojumu un pašvērtējumu.

## Vajadzīgās bibliotēkas

- Python 3
- pandas
- scikit-learn

Uzinstalēšana:

```
pip install pandas scikit-learn
```

## Kā palaist

Atver termināli projekta mapē un palaid skriptus pēc kārtas:

```
python 01_tirisana.py
python 02_modelis.py
```

## Rezultāts

| | Precizitāte |
|---|---|
| Modelis (lēmumu koks) | 95.2% |
| Bāzes līnija (vienmēr "Adelie") | 44.0% |

Sīkāks skaidrojums ir failā `rezultati.md`.
