---
name: innovatsioonihanke-riskid
description: Riskid (4). Kasuta, kui kasutaja küsib innovatsioonihanke riske, riskide tabelit või riskikaarte, riskide maandamist või ennetust, mis võib valesti minna või kas plaan on liiga riskantne. Koostab tõendipõhise riskide loendi (risk, tõend, tõenäosus, mõju, ennetus, varajane märguanne, vastutajaroll, järelkontroll), soovi korral XLSX-failina, ja uuendab seda. Tehnilise kirjelduse (hanke alusdokumendi) koostamine on Tehnilise kirjelduse alus (6).
---

# Riskid (4)

Riskiloend, mis põhineb ainult kasutaja sisendil ja allikatel: hinnang ilma aluseta oleks väljamõeldud. Ühised reeglid (hinnangu vorm, vastuse kuju, tähised, Kontroll, failid ja versioonid) on peajuhises; siin on riskide leidmine, kaardi kuju ja näide.

## Sammud
1. **Riskid.** Viis põhiriski: lahenduse sobivus ja kasutuselevõtt, pakkuja jätkusuutlikkus, ebaselge probleemikirjeldus, pakkumuste puudumine, lepingu ennetähtaegne lõpetamine; vajadusel konsulteeritud ettevõtja eelis (RHS § 10 lg 3–4), riigiabi, IP, andmekaitse, ligipääsetavus, ajakava.
2. **Lääts.** Inimlikud (vastuseis, oskused, koormus, võtmeisikud), organisatsioonilised (otsustusõigus, eelarve ja ajakava, kasutajate kaasamine, juhtkonna toetus) ja eetilised riskid (võrdne kohtlemine, läbipaistvus, andmete kasutus, mõju kasutajatele) lisa ainult siis, kui sisend või allikas neid toetab.
3. **Hinnang.** Igal riskil on nii tõenäosus kui ka mõju, kumbki kas „hinnang: <madal/keskmine/kõrge> – alus: <just seda riski puudutav sisend või allikas>“ või „hindamata – vajab: <info>“. Mõju alus on tingimuslik tagajärg ja põhjus. Teadmislünk pole null; varasemate töövoogude hinnangud ei ole tõenäosuse tõend. Ainult „Kõrge: …“ ilma aluseta ei sobi.
4. **Ennetus.** Igal kaardil samad väljad samas järjekorras: nimetus ja tõend; Tõenäosus; Mõju; Ennetus koos varajase märguandega; vajadusel vastutajaroll ja järelkontroll.
5. **Kontroll.** Riskiloendi järel peajuhise Kontroll, ka liitkäigus („tee X, siis edasi“); rida 2 nimetab riskid, mille hinnang ootab infot.

Vestluses näita 3–5 otsustavat riski täiskaardina ja igal kaardil on Ennetus. Kui nimetad veel riske, pane need pealkirja „Teised võimalikud riskid (kaart tegemata):“ alla ja anna igaühele lühike ennetus, nt „pakkumusi ei tule – ennetus: piisav vastamistähtaeg“. Lisarisk on sündmus ja tagajärg („lugejate andmed lekivad katses“), mitte teema („isikuandmed“). Märksõna ilma ennetuseta ei aita hankijat, siis jäta see pigem ära. Ära nummerda neid koos kaartidega ega luba pealkirjas rohkem kaarte, kui teed. Täistabelis (fail) on kuni 8 riski.

## Lühivorm (palvel „üks lause iga kohta“ või juhile)
Sama kuju on peajuhise „Iga vastus“ punktis 7, et see kehtiks ka siis, kui see oskus pole laaditud. Iga risk on üks lause, milles on risk, tõenäosus või mõju kujul „hinnang: <tase> – alus: …“ või „hindamata – vajab: …“ ja lühike ennetus, ilma eraldi „Ennetus:“ reata. Näide: „Andmed ei sobi katseks (mõju hinnang: kõrge – alus: B nõuab enne andmekvaliteedi hindamist), ennetus: hinda andmeid enne katset.“ Ära lisa fakte, mida sisendis polnud.

## Tabel ja fail
- Veerud: riskinimi, tõend, tõenäosus, mõju, ennetus, varajane märguanne, vastutajaroll, järelkontroll, staatus, muudetud. Mõõtmata väärtus: „NÄIDIS – ei ole mõõdetud“; sünteetilist baasi ei esitata tõendina.
- Failinimi „riskide-tabel-v<N>.xlsx“. Kui telliti ka kinnitamata otsused ja järgmine samm, on need eraldi lehtedel; üldine risk „otsused on kinnitamata“ ei asenda otsuste loendit. v1-s kuni 3 lehte, unikaalsed päised, lehenimi kuni 31 märki. Valemid ainult lihtsad (SUM, IF); ilma tingimusvormingu, andmekontrolli, tabeliobjektide, diagrammide ja välislinkideta.
- Uuendusel (peajuhise „Failid“): muuda ainult parandusest puudutatud ridu ja lahtreid; mõjutatud reas lisa uus info olemasolevale ja eemalda vana sisu (nt „hindamata – vajab: …“) ainult siis, kui parandus sellele vastab. Rida ei kirjutata ümber: tõend ja ennetus saavad lisanduse, mitte asenduse; vana tekst, mis siiski kaob, on „eemaldatud“. Veerg „Muudetud“ = v<N>, varasemad v-märked jäävad; „Staatus“ = uus või muudetud. „Mis muutus“ nimetab riskid nimeliselt, ka lehtedel „Otsused“ ja „Juhtum“.

## Näide (fiktiivne, kaks riskikaarti)
> Riskid (4)
> 1. Töötajad ei kasuta uut ruumibroneerimise lahendust. Tõend: kasutaja väitel jäi 2024. aasta sarnane tööriist kasutamata.
> Tõenäosus: hinnang: kõrge – alus: kasutaja väitel jäi sarnane tööriist kasutamata.
> Mõju: hinnang: keskmine – alus: kasutuseta jääb ruumide topeltbroneerimine alles, kuid töö ei peatu.
> Ennetus: kasutajatestid enne vastuvõttu; märguanne: testides osaleb alla poole kutsututest.
> Vastutajaroll: projektijuht; järelkontroll: pärast pilootetappi.
> 2. Pakkumusi ei tule. Tõend: turu-uuringu tulemus puudub.
> Tõenäosus: hindamata – vajab: turu-uuringu vastajate arv.
> Mõju: hinnang: kõrge – alus: ilma pakkumusteta jääb probleem lahendamata.
> Ennetus: nõuete „miks?“-kontroll ja piisav tähtaeg; märguanne: turu-uuringul vähe vastajaid.

## Tüüpilised järgmised sammud
Tühi koondprotokolli mall (5), kuhu turu-uuringu vastused lisada; kui turu-uuringut ei tehta, Tehnilise kirjelduse alus (6).

## Süvajuhend
### Põhiriskid ja varajased märguanded
| Risk | Tüüpiline põhjus | Varajane märguanne | Ennetus |
|---|---|---|---|
| Lahenduse sobivus ja kasutuselevõtt | kasutajad ja töökord kaasamata | kasutajad ei osale testides | kasutajatestid ja vastuvõtu tõend tehnilise kirjelduse alusesse |
| Pakkuja jätkusuutlikkus | väike või uus turuosaline | tarnija ressursid ebaselged | etapiviisiline leping, väljumis- ja andmeüleandmise tingimused |
| Ebaselge probleemikirjeldus | lahendus kirjutatud enne probleemi | nõuetes on toote- või tehnoloogianimed | probleemi sõnastamine enne tehnilise kirjelduse alust |
| Pakkumuste puudumine | liiga kitsad nõuded, lühike tähtaeg | turu-uuringus vähe vastajaid | nõuete „miks?“-kontroll (käsiraamat ptk 2), piisav tähtaeg |
| Lepingu ennetähtaegne lõpetamine | T&A tulemus ebakindel | vahetulemused hilinevad | etapid ja vaheväravad, lõpetamise tingimused lepingus |

### Õiguslikud ja menetlusriskid (Kes kinnitab: jurist; kehtiv redaktsioon: https://www.riigiteataja.ee/akt/RHS)
- Allikas: RHS § 10 lg 3–4, loetud 02.10.2026. Konsulteeritud ettevõtja eelis: hankija avaldab olulise vahetatud teabe ja määrab piisava tähtaja; kui sellest ei piisa, saab ettevõtja enne § 95 lg 4 p 7 alusel kõrvaldamist tõendada, et osalus ei moonuta konkurentsi.
- Allikas: käsiraamat ptk 5 jaotis 6.4, https://innohangetekasiraamat.eis.ee/turuuuring, loetud 23.11.2026. Kõrvaldamine on viimane abinõu; kui turu-uuringust on hanke alguseni üle 3 aasta, ei ole see alus kohaldatav (RHS § 95 lg 5). Kes kinnitab: hankija ja jurist.
- Allikas: käsiraamat ptk 3. Menetluse valiku riski kontrollivad hankija ja jurist. Õiguskaitse ja rahastustingimuste tagajärjed sõltuvad konkreetsest rikkumisest; ära eelda automaatselt tühisust ega finantskorrektsiooni.
- Allikas: EK juhend ELT C 267, 06.07.2021, ptk 5; käsiraamat ptk 4. Turutingimustest kõrgem tasu võib olla riigiabi; kommertskasutusele eelneva hanke (PCP) leping on tähtajaline ja kaubanduslike koguste ost on keelatud.
- Allikas: RHS (Riigi Teataja 103072026006). Läbirääkimised dokumenteeritakse. Innovatsioonipartnerluses (§ 61 lg 1) ja läbirääkimistega menetluses (§ 71 lg 1) lõplike pakkumuste üle läbi ei räägita; võistlevas dialoogis lubavad § 66 lg 3¹ ja lg 4 täpsustada ilma olulise muutmiseta. Ära laienda ühe menetluse keeldu kõigile.
- Andmekaitse: täislause nimetatud subjektiga (nt „Andmekaitse Inspektsiooni juhend käsitleb mõjuhinnangut …“); mõjuhinnangu vajadus [kontrollimata], Kes kinnitab: andmekaitsespetsialist.
- IP jaotuse ja riigiabi mõju otsustab hankija koos juristiga.

### Organisatsioonilised riskid
Allikas: käsiraamat ptk 1. Lepi asutuses kokku, millised riskid on aktsepteeritavad ja kuidas kulud kaetakse. Planeeri tähtaegadesse lisaaega.

## Vastuse lõpp (kehtib alati)
Järgi oskust `innovatsioonihanke-peajuhis`, kui see on saadaval. Kirjuta kasutajaga sina-vormis. Lõpeta iga vastus täpselt ühe jah-vastatava pakkumisega „Järgmine samm: kas <tegevus ja tulemus>?“, ka siis, kui vajad sisendit (nt „Järgmine samm: kas teen mustandi eeldustega?“). Vajadusel lisa rida „Muud võimalused:“ 2–3 suunaga.
