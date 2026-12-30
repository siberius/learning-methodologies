# Výsledky zkoušek

Zkoušky modelů níže pracují s vybranými českými úlohami. Srovnávací výchozí verzí pro dřívější modelové zkoušky byla 1.6.2. Některé běhy použily starší verze, jiné určitou pracovní kopii. Výsledek platí pro konkrétní běh, ne pro celé vydání. Rozlišujeme, co asistent skutečně načetl, co navrhl model a co udělala aplikace v Chrome. Žádná z těchto zkoušek neměřila učení ve třídě.

| Model a úloha | Jak dostal skill | Co jsme ověřili |
|---|---|---|
| Codex CLI 0.155.1, GPT-6 Astra, starší kontrola spuštění | Automatické rozpoznání u dvou starších verzí | V malé sérii se obě verze správně rozhodly v 6 z 6 zadání. Nešlo o závěrečnou zkoušku přestavby se současným kandidátem. |
| Antigravity, Gemini Hydrogen Medium, starší srovnání návrhů | Výslovně vložené české jádro a vybrané podklady | Doplnění nabídky metod pomohlo u vybraných návrhů. Oba porovnávané HTML prototypy prošly prohlížečovými kontrolami, takže lepší kód se neprokázal. |
| Gemini a Claude Sonnet, rozlišení RVP a ŠVP | Výslovně vložený skill proti podrobnému zadání | Doběhlo sedm z osmi odpovědí a všechny splnily stejná kritéria. Osmou zastavil limit Sonnetu. Obstálo i podrobné zadání bez skillu. |
| Gemini, nová hra a samostatná papírová úloha | Výslovně vložený skill proti podrobnému zadání | Obě varianty hry prošly vybranými cestami v prohlížeči. Skill dal hře odlišnější metodickou alternativu; na papíře dalo podrobné zadání žákovi užitečnější kontrolní otázku. |
| Gemini, řazení kroků v offline hře | Výslovně vložený skill se dvěma podklady proti čtyřem | Oba výstupy prošly 16 z 16 kontrol ve správné i chybné větvi. Dva podklady v tomto srovnání ušetřily asi 35% vykázaných vstupních tokenů. Nejde o měření běžného načítání ani nákladů. |
| Antigravity CLI 1.6.1, Gemini Hydrogen Medium, úprava existující hry | Automatické rozpoznání; log potvrdil čtení lokálního kandidáta pod dočasným názvem | Model bez zmínky o skillu přidal po druhé chybě otázku, ostatní části souboru nechal beze změny. Nové i kontrolní scénáře v prohlížeči prošly. Netestovali jsme přednost vůči globální instalaci stejného jména. |
| Codex CLI 0.155.1, dřívější pokus o úplnou úpravu s automatickým načtením | Bez dokončeného výsledku | Výchozí model nebyl dostupný a běh na Sol zastavil limit před úpravou. Tento běh není úspěch ani selhání automatického načtení. |
| Codex, GPT-6 Sol, Breakout a papírová úloha | Šest výstupů bez skillu, se zveřejněnou 1.6.2 a s pracovní kopií; instrukce výslovně předány | Pracovní kopie zachovala první výsledek a stejný znovu otevřený případ nevykázala jako nový samostatný pokus. Aplikace ovšem po obnovení zapomněla pomoc v nácviku. Nešlo o test automatického načtení. |
| Gemini Hydrogen Medium, pružina a PhET, offline pracovní balíček z 21. 12. 2026 | Výslovně předané české instrukce shodné s balíčkem | Výchozí modelový výstup Pružiny nesplnil ani jednu ze tří kontrol samostatnosti při zablokovaném úložišti nebo po obnovení. PhET připsal samostatnost i při zablokovaném úložišti. Zkušební změna mimo balíček u Pružiny kontrolám samostatnosti pomohla, ale další skupině zůstal viditelný starší volný text. Ruční oprava prošla oběma sadami kontrol; nešlo o další úspěšný výstup modelu. |

Prohlížečové zkoušky proběhly v oddělených relacích s fiktivními daty. Pilot s učitelem je připravený, zatím neproběhl. Offline kandidát EN/CS se nainstaloval v čistém místním projektu. V oddělené zkoušce Astra a Chrome prošlo všech devět kontrol obrázkových voleb včetně předání, přeházení a obnovy. Anglický skill dostal výslovně jedno německé a dvě česká zadání. Zkoušky nezaručují automatické načtení u všech úloh ani modelů. Výsledky nedokládají obecnou převahu nad kvalitním samostatným zadáním.

## Offline kontroly

Z kořene repozitáře spusť `python3 -m unittest discover -s tests -v` a `python3 scripts/run_evals.py`. Dne 21. 12. 2026 prošlo 11/11 jednotkových testů, 24/24 kontrol podle klíčových slov a 15/15 statických vzorů pro linter. [Přehled statických kontrol](../../docs/BENCHMARK.md) vysvětluje, co znamená každý výsledek. Nespouští jazykový model ani neměří automatické načtení skillu. Pokud linter nic neoznačí, znamená to jen, že se neuplatnila jeho pravidla. Není to doklad přístupnosti, kvality výuky ani bezpečnosti aplikace.

Samostatný [protokol osmi modelových úloh](OVERENI-MODELU.md) je plán zkoušky. Tabulka výše jeho kompletní běh nepopisuje.

## Cílené posuzování řešení: příprava 2.0

Dne 29. 12. 2026 prošlo v místním kandidátu 16 jednotkových testů (7 stávajících testů linteru a 9 nových kontrol metody). Nové zkoušky porovnávají správný a chybný součet na 10 zadaných vstupech, dvě rovnocenné opravy, čtyři případy převodu jednotek, další nezamýšlenou chybu, nejednoznačné zadání, shodu nativní a samostatné české i anglické verze, metadata, verze instalačních návodů a výslovná bezpečnostní a hodnoticí pravidla. Stávající kontroly klíčových slov a statického korpusu prošly 24/24 a 15/15. Jedná se o deterministické kontroly příkladů, generované dokumentace a statických pravidel. Neměří automatické načtení skillu, nový výstup modelu, bezpečnost výsledné aplikace ani výsledky učení.
