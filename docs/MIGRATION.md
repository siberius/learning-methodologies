# Migration to 2.0.0

The English skill remains `learning-methodologies`; the Czech skill remains `vzdelavaci-metodiky` and includes its RVP/ŠVP reference. Both retain native and standalone formats. Native source files live in [skills/learning-methodologies](../skills/learning-methodologies/) and [skills/vzdelavaci-metodiky](../skills/vzdelavaci-metodiky/); the install IDs are unchanged. Six other languages use the English skill with a localised guide and a prompt in the user's language.

| Guide | Old ID at v1.6.2 | ID in 2.0.0 |
|---|---|---|
| [Deutsch](../de/README.md) | `lernmethoden` | `learning-methodologies` |
| [Español](../es/README.md) | `metodologias-de-aprendizaje` | `learning-methodologies` |
| [Français](../fr/README.md) | `methodologies-apprentissage` | `learning-methodologies` |
| [Polski](../pl/README.md) | `metodyki-nauczania` | `learning-methodologies` |
| [Русский](../ru/README.md) | `metodiki-obucheniya` | `learning-methodologies` |
| [Українська](../uk/README.md) | `metodyky-navchannya` | `learning-methodologies` |

## Choose when to move

1. You can keep an existing legacy installation. For a fresh install of the old edition, pin [v1.6.2](https://github.com/siberius/learning-methodologies/releases/tag/v1.6.2) and use the old ID. The language guides show both commands. An unpinned command using an old ID may no longer work.
2. To move, install the new ID in a test project first. Give the assistant a task in your language and ask for the response in that language. Do not invoke both entries for the same task.
3. When you are ready, remove only the old registration you actually used in that client, project or user scope. The new installation does not remove it automatically. Never delete the old checkout or tag as a migration step.

## Česky

Plný český skill zůstává pod názvem `vzdelavaci-metodiky` včetně RVP/ŠVP. Šest dalších jazyků dostává návod k anglickému skillu. Pro původní instalaci použij konkrétní instalační název a tag `v1.6.2`. Přechod vyzkoušej nejdřív v čistém projektu.
