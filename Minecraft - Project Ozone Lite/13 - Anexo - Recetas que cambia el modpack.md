# Anexo: recetas que cambia el modpack
Vuelve al [README](README.md)

Sacadas de `scripts/*.zs` del servidor. Las cuadrículas van por filas (arriba / medio / abajo) y `_` es un hueco vacío. Todo lo que no esté aquí es la receta normal: mírala en JEI.

## Armaduras: cada una se hace desde la anterior
El patrón es siempre el mismo: **la pieza anterior rodeada del material nuevo** (casco 5, peto 8, grebas 7, botas 4).

| Cadena | Orden |
|---|---|
| Normal | Cuero → Piedra → Malla (iron bars) → Oro → Hierro → Diamante |
| Mekanism | Bronce → Lapislázuli → Refined Glowstone → Osmio → Acero → Obsidiana Refinada |
| Botania | Manasteel → Elementium → Terrasteel |
| Mystical | Diamante, Obsidiana Refinada o Terrasteel → Inferium → Prudentium → Intermedium → Superium → Supremium (con núcleos: ver [Fase 3](04%20-%20Fase%203%20-%20Mystical%20Agriculture%20y%20Supremium.md)) |
| Después de Supremium | **Dark Matter** (ProjectE) o **Carbon** (p455w0rd's Things, con bloques de carbono) |
| Draconic e Infinity | Wyvern → Draconic → Infinity. ❌ El Wyvern no tiene receta |

## Materiales
| Objeto | Receta |
|---|---|
| Fluix Pearl | 4 de polvo de fluix en cruz + ender pearl en el centro |
| Bloque de Ludicrite | `Blutonium EnderPowder Blutonium / Iridio _ Iridio / Blutonium EnderPowder Blutonium` (bloques de iridium y Ender Crystal Powder) |
| Starry Emerald | `Gaia Pixie Gaia / Esmeralda Estrella Esmeralda / Gaia Esmeralda Gaia` |
| Gold Casing (salen 2) | `Hierro Rod Hierro / Rod RedstoneAlloy Rod / Hierro Rod Hierro` (Rod = Gold Carbon Rod) |
| Insanium Ingot | 4 de esencia de Insanium en cruz + lingote de Supremium |
| Covalence Dust Low (40) | Manyullyn + Raw Carbon |
| Covalence Dust Medium (40) | Enderium + lingote de carbono |
| Covalence Dust High (40) | Ludicrite + bloque de carbono |
| End Rod (4) | `End Flux End / End Flux End / End LavenderQuartz End` (End = end stone, Flux = Flux-Infused Obsidian Rod) |
| Vidrio (9) | Compressed Sand de Extra Utilities 2, en el horno |
| Silicio | el polvo de Sky Stone de AE2 también cuenta |

## Máquinas y bloques
| Objeto | Receta |
|---|---|
| Metallurgic Infuser | `Osmio IronFurnace Osmio / Conductive SteelCasing Conductive / Osmio IronFurnace Osmio` (Iron Furnace de Furnace Overhaul) |
| ME Controller | `Fluix Platino Fluix / Eng SkyStone Eng / Fluix Platino Fluix` (cristal de fluix puro, placa de platino, Engineering Processor, Smooth Sky Stone) |
| Reactor Controller | `Casing _ Casing / Yellorium Diamante Yellorium / Casing Redstone Casing` |
| Reactor Control Rod | `Casing Grafito Casing / Grafito Redstone Grafito / Casing Yellorium Casing` |
| Reactor Fuel Rod | `Plomo Grafito Plomo / Acero Yellorium Acero / Plomo Grafito Plomo` |
| Reactor Casing Core | `Plomo Grafito Plomo / Hierro Redstone Hierro / Plomo Grafito Plomo` |
| Portal al Deep Dark | `C3 Demonic C3 / Demonic C4 Demonic / C3 Demonic C3` (cobblestone comprimida y Demonic Metal) |
| Endest Furnace | 8 ender pearls alrededor de un Emerald Furnace |
| Zenith Furnace | Endest Furnace + 4 placas de Fluxed Electrum, 2 Pyrotheum, 1 estrella del Nether y 1 Dark Soularium |
| Draconic Grinder | `Iridio WyvernCore Iridio / WyvernSword Horno WyvernSword / Iridio EnergyCell Iridio` (placas de iridium; horno = Ultimate o Zenith) |
| Alchemical Chest | `Low Medium High / _ Cofre _ / Upgrade Estrella Upgrade` (Covalence Dust y Storage Upgrade) |
| Mega Torch | 2 Interdiction Torch, 1 Raw Carbon, 4 troncos y 2 Hyper Diamond |
| Compressor (p455w0rd) | `DarkSteel EmeraldBit DarkSteel / EmeraldBit Framework EmeraldBit / DarkSteel EmeraldBit DarkSteel` |
| Machine Framework (p455w0rd) | 4 Raw Carbon en las esquinas + 4 de vidrio endurecido en cruz |

## Almacenamiento
| Objeto | Receta |
|---|---|
| Quantum DSU | `Iridio Vacuum Iridio / Iridio 64k Iridio / Vacuum Sorter Vacuum` |
| VSU | `Vacuum Sorter Vacuum / Iridio 64k Iridio / Iridio Vacuum Iridio` |
| Quantum Tank | `Node Node Node / Tanque 64k Tanque / Iridio Iridio Iridio` (Retrieval Node de fluidos y tanque de Mob Grinding Utils) |
| Dank Null I | 5 paneles de redstone (esquinas y centro) + 4 de aluminio |
| Dank Null II a VI | el Dank Null anterior en el centro + 4 paneles del nivel + 4 de aluminio |

## En la Extreme Crafting Table (9×9)
La colocación exacta está en JEI. Los totales:
- **Piedra Filosofal, Transmutation Table y Transmutation Tablet:** [Fase 9](11%20-%20Fase%209%20-%20ProjectE.md)
- **Draconic Staff of Power:** [Fase 8](10%20-%20Fase%208%20-%20Draconic%20Evolution.md)
- **Infinity Sword e Infinity Catalyst:** [Fase 10](12%20-%20Fase%2010%20-%20Avaritia%20(final).md)

## Recetas quitadas sin sustituto
Estas son las que afectan a quests:
- ❌ **Armadura Wyvern**: bloquea *Wyvern Armor*, *Draconic Armor* y *One Armor Man*.
- ❌ **Energy Condenser Mk1 y Mk2**: bloquean sus dos quests.

Tampoco se pueden fabricar, aunque no las pide ninguna quest: los colectores y relés de ProjectE, el Watch of Flowing Time, la Gem of Eternal Density, el Repair Talisman (puede salir en un cofre "Legendary"), el Rainbow Generator y el Bag of Holding de Extra Utilities 2, el Alkahestry Tome y los Chance Cubes normales.
