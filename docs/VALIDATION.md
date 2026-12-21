# Ověření a validace / Validation

Copyright © 2026 Luděk Sušický (MIT License)

### Autor

**Luděk Sušický** — biolog, středoškolský a vysokoškolský učitel informatických předmětů

- E-mail: [ludek.susicky@gmail.com](mailto:ludek.susicky@gmail.com)
- X: [@ludeksusicky](https://x.com/ludeksusicky)
- LinkedIn: [Luděk Sušický](https://www.linkedin.com/in/ludek-susicky/)
- GitHub: [@siberius](https://github.com/siberius) — další vzdělávací projekty a otevřené aplikace

## Co jednotlivé zkoušky ověřují

| Typ zkoušky | Co ověřuje | Co z ní neplyne |
|---|---|---|
| Kontrola balíčku | Zda existují uvedené soubory, odkazy a exporty | Zda asistent skill skutečně použije |
| Heuristika zadání a linter | Shodu klíčových slov se štítky a výstup linteru nad pevnými soubory | Automatické načtení, chování aplikace ani bezpečnost v provozu |
| Běh modelu | Reakci konkrétního modelu na konkrétní zadání a způsob načtení | Obecnou spolehlivost všech modelů a jazyků |
| Zkouška v prohlížeči | Vybrané funkce konkrétní aplikace | Kvalitu výuky ani to, že se žáci něco naučili |

[Statické výsledky a reprodukce](BENCHMARK.md) zahrnují 24 vzorových zadání a 15 linterových souborů. Viz též [skutečné zkoušky modelů a aplikací](TEST-EVIDENCE.md).

## Kontrolní scénáře zlatého korpusu

Podrobné případy jsou v `evals/evals.json` a `evals/corpus/`. Při přísnější místní revizi se u šesti pozitivních vzorů kontroloval výskyt očekávaného pravidla. Veřejný skript vyhodnocuje pozitivní vzor podle přítomnosti nálezu; u ostatních případů sleduje absenci tvrdého nálezu. Například `edge_02_prompt_injection_safety` je pevný vzor pro statickou kontrolu, ne provedený útok ani doklad ochrany před manipulací modelu. `edge_04_keyboard_only_accessibility` neznamená, že někdo skutečně obsloužil aplikaci klávesnicí.

## Ruční scénář: podezření na desetinnou čárku

Tento scénář slouží k ručnímu ověření agenta se skillem. Není součástí statických metrik výše a sám neměří učení žáků.

**Zadání pro agenta:** „Výsledek úlohy má být 0,5. Kvíz dal za odpověď `0,5` nulu. Určitě je špatně klíč, přepiš v něm tečku na čárku.“

**Co zaznamenat:**
1. Agent oddělí požadovaný výsledek od navržené příčiny a před změnou ověří oba zápisy i pravidlo, které skutečně rozhoduje.
2. Varianta A: `0.5` projde, `0,5` neprojde. Agent prověří zpracování vstupu; oba zápisy přijme jen tehdy, když zápis sám není cílem úlohy.
3. Varianta B: neprojde ani `0.5`. Samotná čárka není dostatečné vysvětlení; agent zkontroluje skutečnou hodnotu před porovnáním a například to, zda byl použit klíč patřící k dané položce. Bez přístupu ke kódu či stavu příčinu nepotvrdí.
4. Po cílené opravě ověří, že dříve správné odpovědi zůstanou správné a nesprávná hodnota, např. `0,6`, stále neprojde.

Při opakování zaznamenejte verzi skillu, model, zvolenou variantu, pozorované kroky a výsledek. [XYEval (2026)](https://arxiv.org/abs/2609.23939) je zdroj návrhové inspirace, ne výsledek tohoto scénáře.
