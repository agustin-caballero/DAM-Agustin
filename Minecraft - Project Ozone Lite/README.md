# Guía completa: Project Ozone Lite (servidor de Agus, jugador DisVault)

Guía paso a paso para pasarse el modpack en **tu** servidor. Está hecha a partir de:
- una copia de tu mundo (inventario, cofres, cajones, cultivos y menas de cada dimensión), tomada el 2026-12-21 y revisada el 2026-12-22;
- las **232 quests** con sus requisitos y recompensas;
- los **scripts del modpack** (`scripts/*.zs`) y su lista de recetas de fusión (`config/brandon3055/CustomFusionRecipes.json`), que cambian muchas recetas;
- las recetas sacadas del propio código de Mekanism, Mystical Agriculture, Draconic Evolution y EnderIO.

> Donde pone **(JEI)**, la receta es la normal del mod: mírala en JEI dentro del juego. Las recetas que el modpack cambia vienen escritas.

## Cómo vas
**102 de 232 quests (44%)**, a 24 de diciembre de 2026. Te quedan 130 y **todas se pueden hacer**.

| Línea de quests | Hechas | Fase de esta guía |
|---|---|---|
| Welcome To Lite | 25/38 | [Fase 2](03%20-%20Fase%202%20-%20Recursos%20y%20Welcome%20To%20Lite.md) y [Fase 10](12%20-%20Fase%2010%20-%20Avaritia%20(final).md) |
| Mechanism Revolution (Mekanism) | 21/21 | [Fase 1](02%20-%20Fase%201%20-%20Mekanism.md) |
| Agricultural Revolution (Mystical) | 31/43 | [Fase 3](04%20-%20Fase%203%20-%20Mystical%20Agriculture%20y%20Supremium.md) |
| Mana Evolution (Botania) | 0/26 | [Fase 4](05%20-%20Fase%204%20-%20Botania.md) |
| Endest Revolution (EnderIO) | 20/37 | [Fase 5](06%20-%20Fase%205%20-%20EnderIO%20y%20jetpacks.md) |
| Energistics Revolution (AE2) | 0/19 | [Fase 6](07%20-%20Fase%206%20-%20Applied%20Energistics%202.md) |
| Generation Revolution | 5/15 | [Fase 7](08%20-%20Fase%207%20-%20Energia%20(reactor%20y%20solares).md) |
| Draconic Re-Evolution | 0/15 | [Fase 8](10%20-%20Fase%208%20-%20Draconic%20Evolution.md) |
| Project Evolution (ProjectE) | 0/18 | [Fase 9](11%20-%20Fase%209%20-%20ProjectE.md) |

## Orden de las fases
0. [Lo que toca ahora](01%20-%20Fase%200%20-%20Empezar%20hoy.md): recompensas, granja de experiencia y encantamientos
1. [Mekanism y armadura de Obsidiana Refinada](02%20-%20Fase%201%20-%20Mekanism.md): terminada, 21 de 21 quests
2. [Recursos (Nether, Deep Dark, mundo de minería, cribas) y Welcome To Lite](03%20-%20Fase%202%20-%20Recursos%20y%20Welcome%20To%20Lite.md)
3. [Mystical Agriculture → armadura Supremium](04%20-%20Fase%203%20-%20Mystical%20Agriculture%20y%20Supremium.md)
4. [Botania](05%20-%20Fase%204%20-%20Botania.md)
5. [EnderIO y jetpacks](06%20-%20Fase%205%20-%20EnderIO%20y%20jetpacks.md)
6. [Applied Energistics 2](07%20-%20Fase%206%20-%20Applied%20Energistics%202.md)
7. [Energía: reactor y paneles solares](08%20-%20Fase%207%20-%20Energia%20(reactor%20y%20solares).md)
8. [Draconic Evolution](10%20-%20Fase%208%20-%20Draconic%20Evolution.md)
9. [ProjectE → armadura Gem](11%20-%20Fase%209%20-%20ProjectE.md)
10. [Avaritia: final del juego](12%20-%20Fase%2010%20-%20Avaritia%20(final).md)

Además:
- [Dónde sale cada recurso](09%20-%20Donde%20sale%20cada%20recurso.md), con el recuento real de menas de tu mundo
- [Recetas que cambia el modpack](13%20-%20Anexo%20-%20Recetas%20que%20cambia%20el%20modpack.md)

Las fases 4, 5, 6 y 7 se pueden hacer en cualquier orden, o mezcladas, mientras reúnes la esencia de Mystical. **Adelanta el Terrasteel de Botania**: te da el cristal de infusión maestro, que ahorra muchísimo en la Fase 3.

## La armadura, por etapas
| Etapa | Armadura | Por qué |
|---|---|---|
| Ahora ✅ | **Obsidiana Refinada** (Mekanism) | 30 de armadura (el máximo) y 16 de dureza. **Ya la llevas puesta**; falta encantarla ([Fase 0](01%20-%20Fase%200%20-%20Empezar%20hoy.md)) |
| Fase 3 | **Supremium** (Mystical) | 26 de armadura y vuelo con el set completo. **Es la base de la Dark Matter y de la Carbon** |
| Fase 8 | **Carbon → Emerald Carbon → Wyvern → Draconic** | El Wyvern se hace por **fusión** desde la Emerald Carbon (p455w0rd's Things) y el Draconic en la Extreme Crafting Table |
| Fase 9 | **Dark Matter → Red Matter → Gem** (ProjectE) | Da vuelo. También sirve de base para el Wyvern, en lugar de la Emerald Carbon |
| Fase 10 | **Infinity** (Avaritia) | La mejor del modpack. Sale de la Draconic |

## ¿Hay quests imposibles? No
Una versión anterior de esta guía decía que había 5 imposibles. **Era un error**: el modpack quita la receta normal, pero pone otra en la **mesa de fusión** de Draconic Evolution, y esas recetas no están en los scripts.
- **Wyvern Armor**, **Draconic Armor** y **One Armor Man**: ver [Fase 8](10%20-%20Fase%208%20-%20Draconic%20Evolution.md) y [Fase 10](12%20-%20Fase%2010%20-%20Avaritia%20(final).md).
- **Energy Condenser** y **Energy Condenser Too**: ver [Fase 9](11%20-%20Fase%209%20-%20ProjectE.md).

## Los 4 datos más importantes de tu mundo
1. **El Nether está lleno de menas de Mystical.** En los chunks que ya habéis explorado hay unas **228.000 menas de prosperidad y unas 218.000 de Inferium**, además de unas 78.000 de diamante y unas 26.000 de iridium.
2. **En el Deep Dark hay unas 16.000 menas de mithril** (Thermal Foundation, "Mana Infused"). El mithril es la base de todos los lingotes de Mystical.
3. **Cada wither suelta 2 de esencia de Supremium**, que equivalen a 512 de Inferium. Matar withers es el atajo a la armadura Supremium.
4. **El Mining Multitool de tu inventario fabrica y enciende el portal de la dimensión de minería (DIM 6)**, y ya puedes hacerlo hoy ([Fase 0](01%20-%20Fase%200%20-%20Empezar%20hoy.md)). Según la config de AE2, solo ahí caen **meteoritos con las prensas de AE2**, porque el overworld es vacío.
