# Statické kontroly Learning Methodologies

Copyright © 2026 Luděk Sušický (MIT License)

Tato sada nespouští AI model. Kontroluje shodu jednoduché klasifikace zadání s očekávanými popisky a chování linteru na pevných vzorech. [Zkoušky s modely](TEST-EVIDENCE.md) jsou vedené odděleně.

### Autor

**Luděk Sušický** — biolog, středoškolský a vysokoškolský učitel informatických předmětů

- E-mail: [ludek.susicky@gmail.com](mailto:ludek.susicky@gmail.com)
- X: [@ludeksusicky](https://x.com/ludeksusicky)
- LinkedIn: [Luděk Sušický](https://www.linkedin.com/in/ludek-susicky/)
- GitHub: [@siberius](https://github.com/siberius) — další vzdělávací projekty a otevřené aplikace

## 1. Architektura evaluačního rámce

1. **Heuristika klíčových slov:** Porovná 24 ukázkových zadání s ručně zadaným rozlišením „v záběru“ a „mimo záběr“. Nečte text skillu, nespouští model a neměří jeho aktivaci.
2. **Linter:** `scripts/didactic_lint.py` hledá vybrané vzory v souborech. Nespouští aplikaci v prohlížeči.
3. **Vzorové soubory:** `evals/evals.json` a `evals/corpus/` obsahují 15 případů s očekávaným výsledkem.
4. **Spuštění kontrol:** `scripts/run_evals.py` porovná skutečný výstup s očekáváním a zapíše místní report do `evals/benchmark.json`.

## 2. Souhrnné výsledky benchmarku

| Co bylo porovnáno | Výsledek na pracovní kopii, 21. 12. 2026 |
|---|---:|
| Heuristika se shodla s očekávaným rozlišením zadání | 24/24 |
| Koš A: očekávané pravidlo nalezené při přísnější místní revizi | 6/6 |
| Koš B: linter nevydal tvrdý nález na čistém vzoru | 5/5 |
| Koš C: linter nevydal tvrdý nález na hraničním vzoru | 4/4 |
| Jednotkové testy linteru a vyhodnocení reportu | 11/11 |

Čísla platí jen pro uvedené vzory. Například průchod Košem C neověřuje ochranu před manipulací instrukcí ani skutečné ovládání klávesnicí. Doba běhu závisí na prostředí. Výsledky nejsou mírou pedagogické kvality ani měřením učení.

## 3. Detailní rozpad scénářů ve zlatém korpusu

### Koš A: Záchyt očekávaného pravidla

Příklady pokrývají vydávání opakovaného pokusu po odhalení řešení za zvládnutí učiva, neukončenou sérii otázek, smyšlená laboratorní data, nevhodné zámky podle Bloomovy taxonomie, zamítnutí správného alternativního zápisu a přidávání nepotřebného backendu. Přísnější místní revize kontrolovala konkrétní pravidlo. Stávající skript repozitáře vyhodnocuje pozitivní vzor podle přítomnosti nálezu, takže čísla z obou kontrol nejsou zaměnitelná.

### Koš B: Čisté vzory

Vzorové vstupy obsahují kosmetickou úpravu, přímý výklad, offline kvíz, doložené kurikulum a model ideálního rezistoru. Sleduje se absence tvrdého nálezu, nikoli chování agenta při úpravě kódu.

### Koš C: Provozní meze, školní realita a bezpečnost

Příklady obsahují ošetření timeoutu, práci s nedůvěryhodným vstupem, výuku s jedním projektorem a přiřazovací aktivitu s klávesnicí. Výsledek říká, zda linter vzor označil tvrdým nálezem; neprokazuje bezpečnost, přístupnost ani funkčnost aplikace.

## 4. Spuštění a reprodukce benchmarku

Z kořene repozitáře s adresáři `scripts/`, `tests/` a `evals/` spusť:

```bash
python3 -m unittest discover -s tests -v
python3 scripts/run_evals.py
```

Druhý příkaz přepíše místní `evals/benchmark.json`. Tyto příkazy nejsou součástí výukového balíčku CS/EN a k použití skillu je nepotřebuješ.
