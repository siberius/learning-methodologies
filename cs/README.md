# Vzdělávací metodiky

[English](../README.md)

Vzdělávací metodiky jsou instrukce pro AI asistenta, ne výuková aplikace. Hodí se k návrhu či kontrole hry, simulace, aplikace i samostatné papírové úlohy. Pokud ještě není rozhodnuto o způsobu výuky, asistent může porovnat možnosti a jednu doporučit. Vybere učitel.

> **Článek a metodika na Vibemaker:** [Ať vaše výuková aplikace opravdu učí](https://vibemaker.cz/clanek/vzdelavaci-metodiky-pro-vibekoding/)

[![Vzdělávací metodiky](../docs/learning-methodologies.gif)](https://vibemaker.cz/clanek/vzdelavaci-metodiky-pro-vibekoding/)

**Verze 2.0** zachovává plný český i anglický skill. Šest dalších jazyků nabízí vlastní návod k anglickému skillu. Aktualizace metod přidává cílené posuzování správných i chybných řešení s ověřeným učitelským klíčem a zkouškou přenosu. Jde o pomůcku při návrhu, nikoli důkaz účinnosti výuky.

## Rychlý start pro učitele

Načti `vzdelavaci-metodiky` pomocí [instalačního příkazu s uvedenou verzí](#instalace-a-rychlé-spuštění) nebo přilož asistentovi [samostatný Markdown](vzdelavaci-metodiky.md). Pak otevři projekt nebo přilož úlohu. Popiš, co si mají žáci osvojit a kde se zasekávají. Například:

> Použij `vzdelavaci-metodiky` a podívej se na tuhle hru. Když žák udělá chybu, ukáže jen „Špatně“. Navrhni dva různé způsoby, jak mu pomoct zjistit, co nevyšlo. U každého popiš, co uvidí žák a co z jeho práce pozná učitel. Jednu variantu doporuč, ale hru uprav až po mém výběru. Zachovej stávající pravidla a vzhled.

**Ilustrační příklad, ne výsledek testu.**

**Před úpravou:** Žák seřadí tři kroky špatně. Hra ohlásí chybu.
**Po úpravě:** Hra nasměruje žáka k tomu, který krok musí předcházet jinému. Při další chybě se může krátce zeptat na pořadí. Při samostatném ověření bez nápovědy si učitel může zvlášť prohlédnout první odevzdaný plán a žákovo zdůvodnění.

U nové hry popiš, co má žák umět. U papírové úlohy si vyžádej zadání pro žáka a oddělený klíč. Skill nevnucuje pevný postup ani provoz AI v hotové aktivitě.


## Instalace a rychlé spuštění

Vyber jednu jazykovou variantu přes [Skills CLI](https://github.com/vercel-labs/skills). `-g` znamená instalaci pro uživatele a `-a codex` vybírá Codex. Pro Claude Code použij `-a claude-code`, případně volbu asistenta vynech a vyber ho interaktivně. Instaluj jen používané varianty.

```bash
npx skills add siberius/learning-methodologies@v2.0 --skill vzdelavaci-metodiky --full-depth -g -a codex
```

Tag určuje zveřejněný obsah, i když je hlavní větev novější. Po instalaci ověř, že klient vidí přesný název skillu a umí otevřít jeho referenci. Instalace sama nedokládá, že ho asistent automaticky použije.

Pro vyzkoušení v jednom projektu vynech `-g` a potom instalaci odstraň přes `npx skills remove vzdelavaci-metodiky`. Pro ruční nastavení nebo klienta, který přijímá přímo Markdown, použij [návod k použití](docs/POUZITI.md).

## Zvol podobu

- [SKILL.md](../skills/vzdelavaci-metodiky/SKILL.md) a složka `references/`: nativní balíček s podrobnostmi načítanými podle úkolu.
- [vzdelavaci-metodiky.md](vzdelavaci-metodiky.md): generovaný samostatný Markdown obsahující jádro i reference.

Obě podoby vznikají ze stejných zdrojů. Pro jeden úkol použij jen jednu.

## Proč metody patří do vývoje pomocí AI

Skill obsahuje didaktické metody vhodné pro návrh a tvorbu vzdělávacích aplikací s pomocí AI. Určují činnost žáka a reakci aplikace: vybavování mění okamžik odhalení, scaffolding nabídku pomoci, hodnocení meze závěrů o výkonu a rámce sebeřízení žáka (např. FALR) aktivní interakci s AI, aby žák nepřebíral odpověď bez přemýšlení. Generovaný kód tak dostává ověřitelné vzdělávací požadavky. AI při tvorbě neznamená povinnou AI službu v hotové aplikaci. Podrobnosti a hranice vysvětluje [didaktické zdůvodnění](../skills/vzdelavaci-metodiky/references/didakticke-zduvodneni.md).

## Metodický základ

Skill výslovně zahrnuje sokratické učení, Feynmanovu techniku, zónu nejbližšího vývoje a scaffolding, řešené příklady, vybavování a opakování s odstupem, metakognici a sebeřízení žáka ve sdíleném kognitivním prostoru s AI (rámec FALR), práci s chybou, badatelskou výuku, hraní rolí, vrstevnické a kooperativní učení, projektovou výuku, převrácenou třídu a volitelnou gamifikaci.

Bloomova taxonomie pomáhá vymezit cíle. Hodnocení řeší kritéria, rubriky, podmínky pomoci a meze závěrů o učení. Metody jsou nabídka; jejich výběr vychází z cíle a situace.

## Česká doplnění

- RVP se ověřuje v oficiálním zdroji pro daný typ školy, obor a verzi. ŠVP používej jen tehdy, když zadavatel nebo vývojář dodá či výslovně určí konkrétní dokument. Výňatek nedokládá celý ŠVP ani ročníkové zařazení.
- Výuka se sdílenými zařízeními, společnou projekcí a různými předpoklady žáků.
- Čeština jako druhý jazyk a oddělení jazykové a oborové náročnosti.
- České číselné zápisy, jednotky, diakritika a přijímání alternativních odpovědí podle cíle.
- Odborný výcvik, laboratorní příprava a hranice simulovaného výkonu.
- Rozlišení metodického návrhu, pravidel školy a ověřených zkušebních požadavků.
- Podmíněný průvodce modely OpenAI, Claude a Gemini, jejich nastavením a načítáním skillu. Doporučení vycházejí z datované dokumentace, nejde o srovnání výkonu modelů.

Český jazyk neznamená povinné RVP u každého projektu. Aplikace může být offline, bez účtů a bez živé AI.

## Dokumentace

- [Použití a instalace](docs/POUZITI.md)
- [Průvodce pro učitele](docs/PRO-UCITELE.md)
- [Přehled změn](../CHANGELOG.md)

## Další jazykové verze

[English](../README.md) · [Deutsch](../de/README.md) · [Español](../es/README.md) · [Français](../fr/README.md) · [Polski](../pl/README.md) · [Русский](../ru/README.md) · [Українська](../uk/README.md). Šest dalších jazyků používá anglický skill. Dřívější balíčky najdeš pod tagem 1.6.2; viz [přechod na novou verzi](../docs/MIGRATION.md).

## Co skill nezaručuje

Skill pomáhá s návrhem a kontrolou aktivity. Nezaručuje kurikulární soulad, přístupnost, věcnou správnost ani výsledky učení. Hotová aktivita může fungovat offline, bez účtu a bez AI služby. Osobní údaje žáků pro návrh úlohy AI nepotřebuje.

## Autor

**Luděk Sušický** — biolog, středoškolský a vysokoškolský učitel informatických předmětů

- E-mail: [ludek.susicky@gmail.com](mailto:ludek.susicky@gmail.com)
- X: [@ludeksusicky](https://x.com/ludeksusicky)
- LinkedIn: [Luděk Sušický](https://www.linkedin.com/in/ludek-susicky/)
- GitHub: [@siberius](https://github.com/siberius) — další vzdělávací projekty a otevřené aplikace

## Licence

MIT, copyright 2026 Luděk Sušický. Zachovej [úplné licenční oznámení](LICENSE). Odkazované publikace mají vlastní práva.

## Ověření modelů

[Výsledky zkoušek](docs/VYSLEDKY-TESTU.md) oddělují statické kontroly, skutečné běhy modelů a chování v prohlížeči. [Protokol osmi úloh](docs/OVERENI-MODELU.md) zatím neproběhl jako celek. Žádná z těchto zkoušek neměřila učení ve třídě.

[Repozitář na GitHubu](https://github.com/siberius/learning-methodologies)
