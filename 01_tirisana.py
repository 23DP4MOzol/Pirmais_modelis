# =================================================================
# 01_tirisana.py — DATU TĪRĪŠANA
#
# Ko šis skripts dara:
#   1) nolasa oriģinālos pingvīnu datus no faila dati/penguins.csv
#   2) atrod un izmet "sliktās" rindas (dublikāti, trūkstošas vērtības)
#   3) izlabo nepareizus datu tipus
#   4) saglabā iztīrītos datus jaunā failā tirs.csv
#   5) izvada, cik rindu bija, cik izmests un kāpēc, un cik palika
#
# Oriģinālais fails dati/penguins.csv NETIEK mainīts, jo mēs tajā
# neko nerakstām. Mēs tikai nolasām to un rakstām JAUNĀ failā.
#
# Kā palaist (projekta mapē):  python 01_tirisana.py
# =================================================================


# "import" nozīmē "ielādē bibliotēku, lai varu izmantot tās funkcijas".
# pandas ir bibliotēka darbam ar tabulām (līdzīgi kā Excel, tikai ar kodu).
# "as pd" nozīmē, ka turpmāk rakstīsim īsāk: "pd" nevis "pandas".
import pandas as pd


# -----------------------------------------------------------------
# DATU NOLASĪŠANA
# -----------------------------------------------------------------

# pd.read_csv() atver CSV failu un pārvērš to tabulā (pandas to sauc "DataFrame").
# Tabulu saglabājam mainīgajā "dati", lai ar to varētu strādāt tālāk.
# Failā trūkstošās vērtības ir uzrakstītas kā "NA" — pandas tās automātiski
# atpazīst un pārvērš par īpašu tukšu vērtību NaN ("Not a Number").
dati = pd.read_csv("dati/penguins.csv")

# len(dati) atgriež rindu skaitu tabulā.
# Saglabājam to, lai beigās varētu parādīt, cik rindu bija pašā sākumā.
sakuma_rindas = len(dati)


# -----------------------------------------------------------------
# 1. SOLIS: DUBLIKĀTI
# -----------------------------------------------------------------
# KĀPĒC: izmetam pilnīgi vienādas rindas, jo viens un tas pats pingvīns divreiz varētu nonākt gan treniņa, gan testa datos, un modeļa pārbaude būtu negodīga.

# Pirms izmešanas atceramies, cik rindu ir tagad.
pirms = len(dati)

# drop_duplicates() atstāj tikai vienu eksemplāru no katras rindas, kas atkārtojas.
# Rezultātu ierakstām atpakaļ mainīgajā "dati" (tā tabula tiek atjaunota).
dati = dati.drop_duplicates()

# Cik izmests = cik bija pirms − cik ir tagad.
izmesti_dublikati = pirms - len(dati)


# -----------------------------------------------------------------
# 2. SOLIS: RINDAS BEZ MĒRĪJUMIEM
# -----------------------------------------------------------------
# KĀPĒC: šajos datos ir 2 pingvīni, kuriem trūkst VISU ķermeņa mēru (knābis, spura, svars), tāpēc no tiem nav iespējams neko prognozēt.

# Atceramies rindu skaitu pirms šī soļa.
pirms = len(dati)

# dropna() izmet rindas ar trūkstošām vērtībām (NaN).
# subset=["bill_length_mm"] nozīmē: skaties tikai uz kolonnu "knābja garums".
# Šajos datos, ja trūkst knābja garuma, trūkst arī visu pārējo mēru,
# tāpēc ar vienu kolonnu pietiek, lai atrastu tieši šīs 2 rindas.
dati = dati.dropna(subset=["bill_length_mm"])

# Saskaitām, cik rindu izmestas šajā solī.
izmesti_bez_merijumiem = pirms - len(dati)


# -----------------------------------------------------------------
# 3. SOLIS: TRŪKSTOŠS DZIMUMS
# -----------------------------------------------------------------
# KĀPĒC: pētnieki dažiem pingvīniem dzimumu nenoteica (kolonnā "sex" ir NA), bet modelis izmanto dzimumu kā vienu no pazīmēm, tāpēc šīs rindas izmetam.

# Atceramies rindu skaitu pirms šī soļa.
pirms = len(dati)

# Tas pats dropna(), tikai tagad skatāmies uz kolonnu "sex" (dzimums).
dati = dati.dropna(subset=["sex"])

# Saskaitām, cik rindu izmestas šajā solī.
izmesti_bez_dzimuma = pirms - len(dati)


# -----------------------------------------------------------------
# 4. SOLIS: NEPAREIZI DATU TIPI
# -----------------------------------------------------------------
# KĀPĒC: spuras garums un svars ir veseli skaitļi (piem. 181 un 3750), bet "NA" vērtību dēļ pandas tos nolasīja kā daļskaitļus (181.0), tāpēc pārvēršam atpakaļ par veseliem skaitļiem.

# dati["flipper_length_mm"] — paņem vienu kolonnu (spuras garums).
# .astype(int) — pārvērš visas vērtības par veseliem skaitļiem (int = integer).
# Rezultātu ierakstām atpakaļ tajā pašā kolonnā.
dati["flipper_length_mm"] = dati["flipper_length_mm"].astype(int)

# Tieši tas pats ar kolonnu "body_mass_g" (svars gramos).
dati["body_mass_g"] = dati["body_mass_g"].astype(int)


# -----------------------------------------------------------------
# SAGLABĀŠANA
# -----------------------------------------------------------------

# to_csv() ieraksta tabulu jaunā CSV failā "tirs.csv".
# index=False nozīmē: neraksti failā rindu numurus kā papildu kolonnu.
dati.to_csv("tirs.csv", index=False)


# -----------------------------------------------------------------
# ATSKAITE
# -----------------------------------------------------------------
# print() izvada tekstu ekrānā (terminālī).
# Ja print() iekavās ir vairākas lietas, atdalītas ar komatu, tās tiek
# izvadītas vienā rindā ar atstarpi starp tām.

print("Rindas sākumā:                 ", sakuma_rindas)
print("Izmesti dublikāti:             ", izmesti_dublikati)
print("Izmestas rindas bez mērījumiem:", izmesti_bez_merijumiem)
print("Izmestas rindas bez dzimuma:   ", izmesti_bez_dzimuma)
print("Rindas beigās:                 ", len(dati))
print("Iztīrītie dati saglabāti failā tirs.csv")
