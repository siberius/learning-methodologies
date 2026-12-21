# Použití a instalace

## Kdy skill použít

Při tvorbě vzdělávací aplikace, podstatné změně výukového postupu nebo didaktické kontrole. Kratší postup se hodí pro jednu vzdělávací úlohu, i papírovou, pokud je potřeba rozhodnout o činnosti, podpoře nebo hodnocení. Kvůli barvě tlačítka ani technické opravě bez dopadu na výuku skill nepotřebuješ. Asistent vychází z dostupných informací a doptá se na to, co mění výsledek nebo rozhodnutí o výuce.

## Průběžná rozhodnutí při tvorbě

Když rozhodnutí mění, jak budou žáci pracovat, požádej o několik schůdných možností, konkrétní příklady a doporučení. Asistent může navázat na volby, které vidí v chatu nebo projektu. Pokynem „běžná rozhodnutí vyber za mě“ je můžeš delegovat v rámci úkolu. Drobná offline pomůcka nepotřebuje další infrastrukturu.

## Instalace přes skills.sh CLI

Vyber jednu jazykovou variantu přes [Skills CLI](https://github.com/vercel-labs/skills). `-g` znamená instalaci pro uživatele a `-a codex` vybírá Codex. Pro Claude Code použij `-a claude-code`, případně volbu asistenta vynech a vyber ho interaktivně. Instaluj jen používané varianty.

```bash
npx skills add siberius/learning-methodologies@v2.0.0 --skill vzdelavaci-metodiky --full-depth -g -a codex
```

Tag vybírá verzi **2.0.0**. Příklad ukazuje instalaci pro uživatele; instalaci pro jednotlivý projekt spravuje CLI jinak. Podrobnosti najdeš v dokumentaci CLI k vybranému režimu. Při kontrole ověř, že klient ukáže správný název skillu a asistent umí otevřít jeho referenci. To ještě není zkouška automatického načtení.

Pro jeden projekt vynech `-g` a kopii potom odstraň přes `npx skills remove vzdelavaci-metodiky`. Používej kopii s uvedenou verzí, kterou si můžeš prohlédnout před zadáním úkolu.

## Nativní balíček

Udržuj `SKILL.md` a celou složku `references/` pohromadě v balíčku `vzdelavaci-metodiky`. Instaluj podle podporovaného mechanismu klienta a ověř jeho nabídku skillů. Samotné uložení Markdownu na disk nezaručuje objevení nebo použití.

U klientů se společnou složkou může cesta vypadat takto:

```text
~/.agents/skills/vzdelavaci-metodiky/
  SKILL.md
  references/
  LICENSE
```

Claude Code běžně používá `~/.claude/skills/`. Při místní integraci zachovej stávající uživatelské soubory a nejprve zkontroluj konflikty. V bance mohou být registrace odkazy na udržovaný zdroj. Není potřeba kopírovat všechny metodiky do každého projektu.

## Samostatný Markdown

Předej agentovi `vzdelavaci-metodiky.md` a výslovně požádej o jeho použití. Soubor obsahuje i podrobné reference a úplné licenční oznámení, nevyžaduje sousední soubory. Agent však musí umět pracovat s textovými instrukcemi a mít nástroje a oprávnění potřebné pro skutečný úkol.

## Načítej podle potřeby

| Úkol | Reference |
|---|---|
| Nejasná pomoc, alternativní odpověď či kurikulární tvrzení | `references/priklady-rozhodovani.md` |
| Režimy tutora, pokračování učení a předání stavu | `references/stav-tutora.md` |
| Proč metoda odpovídá cíli a jak mění aplikaci | `references/didakticke-zduvodneni.md` |
| Volba nebo provedení metody, nápovědy a postup | `references/metody.md` |
| Rubrika, bodování, adaptivita a doklady učení | `references/hodnoceni.md` |
| Experiment, model nebo hraní rolí | `references/simulace.md` |
| AI služba v hotové aplikaci | `references/ai-provoz.md` |
| Konkrétní česká škola, RVP/ŠVP či zkouška | `references/ceske-skolstvi.md` |
| Model, uvažování, rychlost nebo přizpůsobení klientovi | `references/modely-a-prostredi.md` |
| Volby tvůrce a návaznost rozhodnutí | `references/dialog-navrhu.md` |
| Reprezentace, multimédia a pozornost | `references/kognitivni-rozhrani.md` |
| Plánování opakování a výběr obtížnosti | `references/adaptivni-procvicovani.md` |
| Herní mechaniky, motivace a přenos | `references/vzdelavaci-hry.md` |

U nativní verze nenačítej vše předem. Sdílená demonstrace nemusí získat individuální účty a offline kvíz nemusí získat chatbot. Jednoduchý úkol také nevyžaduje více agentů.

## Zdroje a jazykové varianty

Samostatné Markdowny vznikají z jádra `SKILL.md` a referencí každé edice. Používej hotové soubory; místní autorský generátor není součástí veřejné kopie ani podmínkou použití.

Instalovatelné edice jsou dvě: česká a anglická. Šest dalších jazyků má [návod k přechodu](../../docs/MIGRATION.md); jejich původní balíčky zůstávají na verzi 1.6.2. Česká edice přidává podmíněná doporučení pro české školy, která do mezinárodní verze nepatří.

## Co znamená ověření

Kontrola metadat, odkazů a exportu prověřuje balíček. Zkušební průchod prověřuje konkrétní chování agenta. Kontrola aplikace a práce se žáky zjišťují další skutečnosti. Výsledky vykazuj zvlášť a nepřeváděj je na nepodložené tvrzení o účinnosti.

Pro porovnání konfigurací použij zveřejněný [protokol osmi úloh](OVERENI-MODELU.md). Hodnoticí kritéria nepředávej testovanému modelu. Sada je připravená, dosud neprovedená; dřívější průzkumné průchody nedokládají spolehlivost napříč poskytovateli. První výstupy a opravy vykazuj odděleně.

Nejprve vybírej podle náročnosti úkolu. Pokud podstatné kritérium selhává i po cílené opravě, postupuj podle pravidel zvýšení uvažování a ukončení pokusů v referenci modelů. Chybějící zdroje nebo nástroje vyšší uvažování nenahradí. Výchozí je standardní rychlost služby; placené zrychlení je samostatná autorizovaná volba.
