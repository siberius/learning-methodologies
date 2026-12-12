# Adaptivní procvičování a pokračování učení

Čti pro opakované relace, plánování nebo výběr obtížnosti. Rozliš kdy opakovat, kterou úlohu zadat a kolik pomoci nabídnout. Nemusí je řídit stejný model.

| Potřeba | Malé provedení | Volitelné rozšíření a předpoklady |
| --- | --- | --- |
| Jedna aktivita | Ověřené úlohy, zřetelná posloupnost, pomoc a stav relace | Obvykle bez trvalého modelu žáka |
| Vybavení po dnech | Výslovný plán návratů a lokální historie | FSRS pro stabilní položky a srozumitelné záznamy opakování |
| Výběr obtížnosti | Ověřené úrovně úloh a průhledné větvení | Elo s vhodnými daty odpovědí, nejistotou a kalibrací |
| Návaznost dovedností | Mapa dovedností se samostatnými doklady | BKT nebo IRT jen se zdůvodněným modelem, daty a ověřením |
| Dlouhodobý plán | Cíl, dostupný čas, aktuální etapa a další úkol | Revidovatelné milníky, otevřené otázky a termíny návratu |

Vysvětli funkci před algoritmem. Zachovej stack projektu; nepřidávej plánovač, server ani účty jen kvůli jejich uvedení zde. Jednoduchá pravidla jsou legitimní s popsanými mezemi. HLR je další trénovaný model vybavení pro vhodná data, nikoli výchozí implementační požadavek.

## Podmínky před adaptací

Vymez stabilní ID položek a dovedností, verze obsahu, interpretaci odpovědi a podmínky pomoci. Rozliš tipnutí, podporu, odhalení a samostatnou odpověď. Dodrž význam hodnocení zvolené knihovny; nepovažuj tiše každou podpořenou odpověď za samostatné vybavení. Herní měnu odděl od modelu učení. Uchovávej minimum dat a časy jen tam, kde je plánování potřebuje.

Urči počáteční chování a použitelnou náhradu při chybějící, poškozené nebo zastaralé historii. Předpoklady ověř na reprezentativních datech včetně jazyka a přístupnosti. Umožni opravu učitelem a přístup k pomoci. Predikce úspěchu je nejistá; univerzální cíl 80–90 % úspěšnosti ani dvě správné odpovědi neměří ZPD a neprokazují zvládnutí. Cílová retence je volba mezi zátěží a očekávaným vybavením, nikoli záruka výsledku.

Při výběru algoritmu využij udržovanou implementaci s ověřenou verzí. Prověř aktualizace, časová pásma a přelom dne, duplicitní odeslání, změnu obsahu, export a obnovu i neplatná data. Rozšíření porovnej s jednoduchým základem; přesnost predikce, zapojení a učení jsou odlišné výsledky. Z času odpovědi neodvozuj diagnózu ani osobnost.

## Uzavření a obnovení etapy

Zaznamenej výsledek, podmínky pomoci, otevřené otázky a proveditelný další krok. Dokončení etapy odliš od doloženého zvládnutí. Vytvoření další etapy automaticky nedokončuje předchozí. Shrnutí zachová potřebné odkazy na důkazy a nejistotu, nikoli celé přepisy. Po návratu přiměřenou úlohou ověř zastaralé předpoklady; přerušení nemaže pokrok.

## Zdroje

- [Agarwalová, Nunesová a Bluntová, 2021](https://doi.org/10.1007/s10648-021-09595-9): přehled školních experimentů podporuje vybavování z paměti. Před odhalením řešení dej prostor pro vlastní pokus; rozpoznání možnosti eviduj odděleně od volného vybavení.
- [Cepeda a kol., 2008](https://doi.org/10.1111/j.1467-9280.2008.02209.x): v experimentu s učením faktů závisel účinný rozestup na době do závěrečného testu. Při plánování vycházej z cíle uchování a organizace výuky; nepřebírej jeden univerzální interval.

[Dokumentace Anki FSRS](https://docs.ankiweb.net/manual/deck-options), [Pelánek o vzdělávacím Elo](https://www.fi.muni.cz/~xpelanek/publications/CAE-elo.pdf) a [Settles a Meeder o HLR](https://research.duolingo.com/papers/settles.acl16.pdf). Popisují konkrétní modely a prostředí, ne účinnost nové aplikace. Při integraci knihovny ověř její aktuální dokumentaci.
