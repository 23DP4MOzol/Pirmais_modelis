# Rezultāti

## 1. Kas ir šie dati un no kurienes tie nāk?

Tie ir mērījumi par 344 pingvīniem, kas savākti no 2007. līdz 2009. gadam
trīs salās pie Palmera pētniecības stacijas Antarktīdā. Datus savāca
Dr. Kristen Gorman un Palmer Station LTER programma. Es tos lejupielādēju no
GitHub repozitorija `allisonhorst/palmerpenguins` (saite ir failā `dati/AVOTS.txt`).

Katrai rindai ir 8 kolonnas: suga, sala, knābja garums, knābja dziļums,
spuras garums, svars, dzimums un gads.

## 2. Kas ar datiem bija nepareizi un ko es izdarīju?

| Problēma | Cik rindu | Ko izdarīju |
|---|---|---|
| Dublikāti | 0 | Pārbaudīju, neviena netika atrasta |
| Rindas bez neviena mērījuma (knābis, spura, svars = NA) | 2 | Izmetu, jo nav no kā prognozēt |
| Rindas bez dzimuma (sex = NA) | 9 | Izmetu, jo dzimums ir viena no modeļa kolonnām |
| Spuras garums un svars bija daļskaitļi (181.0), nevis veseli skaitļi | visas | Pārvērtu par veseliem skaitļiem (int) |

**Sākumā bija 344 rindas, beigās palika 333, kopā izmestas 11 rindas.**

## 3. Ko modelis prognozē un cik labi?

Modelis (lēmumu koks) pēc knābja, spuras, svara un dzimuma prognozē
pingvīna sugu: Adelie, Chinstrap vai Gentoo.

| | Precizitāte uz testa datiem (84 pingvīni) |
|---|---|
| Mans modelis | **95.2%** |
| Bāzes līnija (vienmēr saka "Adelie") | 44.0% |

Starpība ir ļoti liela, vairāk nekā 50 procentpunkti. Bāzes līnija uzmin
mazāk nekā pusi, bet modelis kļūdās tikai 4 gadījumos no 84. Tātad modelis
tiešām ir kaut ko iemācījies no mēriem, nevis vienkārši min.

## 4. Kuras divas kolonnas bija svarīgākās?

1. **flipper_length_mm** (spuras garums), svarīgums 0.55
2. **bill_length_mm** (knābja garums), svarīgums 0.36

Tas ir loģiski:
- Gentoo pingvīni ir daudz lielāki, un to spura vidēji ir 217 mm, bet pārējām
  divām sugām ap 190–196 mm. Pēc spuras var uzreiz atdalīt Gentoo.
- Adelie un Chinstrap ir līdzīga izmēra, bet Adelie knābis ir daudz īsāks
  (vidēji 39 mm pret 49 mm). Pēc knābja garuma var atšķirt šīs divas sugas.

## 5. Viena rinda, kurā modelis kļūdās

| knābja garums | knābja dziļums | spura | svars | dzimums | īstā suga | prognoze |
|---|---|---|---|---|---|---|
| 45.1 | 14.5 | 207 | 5050 | mātīte | **Gentoo** | Chinstrap |

Modeļa pirmais jautājums ir: "Vai spura ir garāka par 207.5 mm?" Ja jā,
pingvīns parasti ir Gentoo. Šai Gentoo mātītei spura ir **207 mm**, tikai
par pusmilimetru īsāka par robežu. Tāpēc modelis viņu ielika "mazo pingvīnu"
grupā un tālāk skatījās tikai uz knābja garumu (45.1 mm, tātad garš), kas
izskatās pēc Chinstrap.

Pēc citiem mēriem ir skaidri redzams, ka tā ir Gentoo: plāns knābis
(14.5 mm, Gentoo vidēji 15.0, Chinstrap 18.4) un liels svars (5050 g).
Modelis kļūdījās, jo tam ir tikai 3 jautājumu līmeņi un viena robeža uz
spuras. Pingvīns, kas atrodas tieši uz robežas, nonāk nepareizajā zarā.

## 6. Ko ar šo modeli NEDRĪKST darīt?

**Nedrīkst to izmantot, lai noteiktu pingvīnu sugu citur pasaulē,
piemēram, Āfrikas pingvīniem vai imperatorpingvīniem zoodārzā.**

Modelis zina tikai trīs sugas un vienmēr atbildēs ar vienu no tām, pat ja
pingvīns ir pavisam citas sugas. Tas ir mācījies tikai no 333 pingvīniem no
trīs salām 2007.–2009. gadā, tāpēc nav zināms, vai šīs robežas (piem.,
spura 207.5 mm) der citām populācijām vai citiem gadiem.

## Pašvērtējums

Izdevās izveidot pilnu ķēdi no neapstrādātiem datiem līdz modelim, kas ar
95% precizitāti ievērojami pārspēj 44% bāzes līniju. Neizdevās saglabāt visas
rindas, jo trūkstošās vērtības es vienkārši izmetu, nevis mēģināju aizpildīt.
Nākamreiz izvēlētos datu kopu ar vairāk "netīrām" problēmām un salīdzinātu
vairākus modeļus, lai redzētu, kurš strādā labāk.
