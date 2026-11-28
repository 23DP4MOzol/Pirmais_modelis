# =================================================================
# 02_modelis.py — MODEĻA APMĀCĪBA UN PĀRBAUDE
#
# Ko šis skripts dara:
#   1) nolasa iztīrītos datus no tirs.csv
#   2) sadala tos treniņa daļā (modelis mācās) un testa daļā (pārbaudām)
#   3) apmāca lēmumu koku, kas pēc ķermeņa mēriem nosaka pingvīna sugu
#   4) aprēķina modeļa precizitāti un bāzes līniju un izvada tās blakus
#   5) izvada divas modelim svarīgākās kolonnas
#   6) parāda rindas, kurās modelis kļūdījās
#
# Kā palaist (projekta mapē, PĒC 01_tirisana.py):  python 02_modelis.py
# =================================================================


# -----------------------------------------------------------------
# BIBLIOTĒKAS
# -----------------------------------------------------------------

# pandas — darbam ar tabulām. "as pd" = turpmāk rakstām īsāk "pd".
import pandas as pd

# "from X import Y" nozīmē: no bibliotēkas X paņem tikai vienu konkrētu rīku Y.
# sklearn ir scikit-learn bibliotēka — gatavi mašīnmācīšanās rīki.

# train_test_split — sadala datus divās daļās: treniņa un testa.
from sklearn.model_selection import train_test_split

# DecisionTreeClassifier — lēmumu koks. Tas mācās uzdot jautājumus,
# piemēram, "Vai spura ir garāka par 207 mm?", un pēc atbildēm izlemj sugu.
from sklearn.tree import DecisionTreeClassifier

# DummyClassifier — "muļķa" modelis, kas neskatās uz datiem un vienmēr
# saka vienu un to pašu atbildi. Ar to aprēķinām bāzes līniju.
from sklearn.dummy import DummyClassifier

# accuracy_score — aprēķina precizitāti: cik daļa no atbildēm ir pareiza.
from sklearn.metrics import accuracy_score


# -----------------------------------------------------------------
# DATU SAGATAVOŠANA
# -----------------------------------------------------------------

# Nolasām iztīrītos datus (tos izveidoja 01_tirisana.py).
dati = pd.read_csv("tirs.csv")

# Modelis saprot tikai skaitļus, bet kolonnā "sex" ir teksts "female"/"male".
# .map({...}) aizstāj katru vērtību pēc vārdnīcas: "female" -> 0, "male" -> 1.
dati["sex"] = dati["sex"].map({"female": 0, "male": 1})

# Saraksts ar kolonnām, no kurām modelis mācīsies. Tās sauc par "pazīmēm".
# Kolonnas "island" (sala) un "year" (gads) NEŅEMAM, jo gribam noteikt sugu
# tikai pēc paša pingvīna ķermeņa, nevis pēc tā, kur vai kad tas noķerts.
pazimes = ["bill_length_mm", "bill_depth_mm", "flipper_length_mm", "body_mass_g", "sex"]

# X — ievaddati: tabula tikai ar pazīmju kolonnām (tas, ko modelis "redz").
X = dati[pazimes]

# y — pareizās atbildes: kolonna "species" (suga), ko modelim jāiemācās uzminēt.
y = dati["species"]


# -----------------------------------------------------------------
# SADALĪŠANA TRENIŅA UN TESTA DAĻĀ
# -----------------------------------------------------------------
# Modeli nedrīkst pārbaudīt uz tiem pašiem datiem, no kuriem tas mācījās —
# tas būtu kā eksāmenā dot tos pašus jautājumus, kas bija mājasdarbā.
#
# test_size=0.25  — 25% datu atliekam testam, 75% izmantojam treniņam.
# random_state=42 — sadalījums ir nejaušs, bet ar šo skaitli tas katru reizi
#                   ir VIENĀDS, tāpēc rezultāti vienmēr sanāk tie paši.
# stratify=y      — katras sugas proporcija abās daļās ir vienāda (lai testā
#                   nenonāktu, piemēram, tikai Adelie pingvīni).
#
# Funkcija atgriež 4 lietas, kuras uzreiz saliekam 4 mainīgajos:
#   X_trenins, y_trenins — mēri un sugas, no kurām modelis mācās
#   X_tests,   y_tests   — mēri un sugas, uz kurām modeli pārbaudām
X_trenins, X_tests, y_trenins, y_tests = train_test_split(
    X, y, test_size=0.25, random_state=42, stratify=y
)


# -----------------------------------------------------------------
# MODELIS: LĒMUMU KOKS
# -----------------------------------------------------------------

# Izveidojam lēmumu koku.
# max_depth=3 — koks drīkst uzdot ne vairāk kā 3 jautājumus pēc kārtas.
#               Tas padara modeli vienkāršu un neļauj tam "iekalt" treniņa
#               datus no galvas (to sauc par pārmācīšanos / overfitting).
# random_state=42 — lai rezultāts katru reizi būtu vienāds.
modelis = DecisionTreeClassifier(max_depth=3, random_state=42)

# .fit() — APMĀCĪBA. Modelis skatās uz treniņa mēriem un pareizajām sugām
# un pats izdomā, kādus jautājumus uzdot, lai sugas atšķirtu.
modelis.fit(X_trenins, y_trenins)

# .predict() — PROGNOZE. Modelis saņem testa mērus (bez atbildēm!) un
# katram pingvīnam pasaka, kāda, pēc tā domām, ir suga.
prognozes = modelis.predict(X_tests)

# Salīdzinām modeļa prognozes ar īstajām sugām.
# Rezultāts ir skaitlis no 0 līdz 1 (piem. 0.95 = 95% pareizi).
modela_precizitate = accuracy_score(y_tests, prognozes)


# -----------------------------------------------------------------
# BĀZES LĪNIJA
# -----------------------------------------------------------------
# Bāzes līnija atbild uz jautājumu: "Cik labi būtu, ja vienkārši vienmēr
# minētu biežāko sugu?" Ja modelis nav labāks par to, tas neko nav iemācījies.

# strategy="most_frequent" — vienmēr saki to sugu, kuras treniņā ir visvairāk
# (šajos datos tā ir Adelie).
baze = DummyClassifier(strategy="most_frequent")

# "Apmācām" — patiesībā tas tikai saskaita, kura suga ir biežākā.
baze.fit(X_trenins, y_trenins)

# Liekam tam "prognozēt" testa datus un aprēķinām precizitāti.
bazes_precizitate = accuracy_score(y_tests, baze.predict(X_tests))


# -----------------------------------------------------------------
# REZULTĀTU IZVADE
# -----------------------------------------------------------------
# f"..." ir "f-virkne": tekstā var ielikt mainīgos figūriekavās {}.
# :.1% nozīmē: parādi skaitli kā procentus ar 1 ciparu aiz komata
# (piem. 0.952 kļūst par "95.2%").

print("--- PRECIZITĀTE UZ TESTA DATIEM ---")
print(f"Modelis (lēmumu koks):       {modela_precizitate:.1%}")
print(f"Bāzes līnija (biežākā suga): {bazes_precizitate:.1%}")

# if / else — ja nosacījums ir patiess, izpilda pirmo daļu, citādi otro.
# Šeit skaidri pasakām, vai modelis ir labāks par bāzes līniju.
if modela_precizitate > bazes_precizitate:
    print("Secinājums: modelis PĀRSPĒJ bāzes līniju.")
else:
    print("Secinājums: modelis NEPĀRSPĒJ bāzes līniju.")


# -----------------------------------------------------------------
# SVARĪGĀKĀS KOLONNAS
# -----------------------------------------------------------------

# modelis.feature_importances_ — katrai pazīmei skaitlis, cik daudz tā
# palīdzēja kokam pieņemt lēmumus. Visi skaitļi kopā = 1.
# pd.Series(...) ieliek šos skaitļus sarakstā kopā ar kolonnu nosaukumiem,
# lai varētu redzēt, kurš skaitlis pieder kurai kolonnai.
svarigums = pd.Series(modelis.feature_importances_, index=pazimes)

# Sakārtojam no lielākā uz mazāko (ascending=False = dilstošā secībā).
svarigums = svarigums.sort_values(ascending=False)

# "\n" ir jaunas rindas simbols — izvadē parādās tukša rinda.
print("\n--- DIVAS SVARĪGĀKĀS KOLONNAS ---")

# .head(2) — paņem tikai pirmās 2 (tātad 2 svarīgākās).
# .items() — dod pārus (kolonnas nosaukums, svarīgums).
# for ... in ... — cikls: atkārto zemāk esošo rindu katram pārim.
for kolonna, vertiba in svarigums.head(2).items():
    # :.2f — parādi skaitli ar 2 cipariem aiz komata (piem. 0.55).
    print(f"{kolonna}: {vertiba:.2f}")


# -----------------------------------------------------------------
# RINDAS, KURĀS MODELIS KĻŪDĀS
# -----------------------------------------------------------------
# Tās vajadzīgas rezultati.md, kur jāizskaidro viena konkrēta kļūda.

# prognozes != y_tests — salīdzina katru prognozi ar īsto sugu.
# Rezultāts ir saraksts ar True (kļūda) vai False (pareizi) katrai rindai.
kluda = prognozes != y_tests

# X_tests[kluda] — atlasa tikai tās testa rindas, kur ir True (kļūda).
# .copy() — izveido atsevišķu kopiju, lai varam tai droši pievienot kolonnas.
kludas = X_tests[kluda].copy()

# Pievienojam kolonnu ar īsto sugu šīm rindām.
kludas["ista_suga"] = y_tests[kluda]

# Pievienojam kolonnu ar to, ko modelis nepareizi paredzēja.
kludas["prognoze"] = prognozes[kluda]

# len(kludas) — cik kļūdu; len(y_tests) — cik bija testa rindu kopā.
print(f"\n--- KĻŪDAINAS PROGNOZES ({len(kludas)} no {len(y_tests)}) ---")

# .to_string() — izvada visu tabulu kā tekstu (lai neko neapgrieztu).
print(kludas.to_string())
