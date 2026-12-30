# Fase 2: recursos y quests pendientes de Welcome To Lite
Vuelve al [README](README.md) · Antes: [Fase 1](02%20-%20Fase%201%20-%20Mekanism.md) · Siguiente: [Fase 3](04%20-%20Fase%203%20-%20Mystical%20Agriculture%20y%20Supremium.md)

Aquí preparas los materiales que hacen falta para el resto del modpack. Los recuentos de menas están en [Dónde sale cada recurso](09%20-%20Donde%20sale%20cada%20recurso.md).

## 2.1 Nether: prosperidad, Inferium, diamantes, iridium
En los chunks del Nether ya explorados hay:

| Mena | Bloques |
|---|---|
| `nether_prosperity_ore` (Mystical) | ~228.000 |
| `nether_inferium_ore` (Mystical) | ~218.000 |
| `nether_diamond_ore` | ~78.000 |
| `nether_iridium_ore` | ~26.000 |
| `nether_osmium_ore` | ~88.000 |
| `nether_emerald_ore` | ~37.000 |
| `nether_carbon_ore` (carbono para p455w0rd's Things) | ~80.000 |

- [ ] **Mina con tu pico de Tinkers** (tiene Fortune III) y la tecla de **Ore Excavation**, que rompe toda la veta de golpe. La tecla está en *Controles*.
- [x] O pon el **Digital Miner** (Fase 1) en el Nether, junto a tu portal. El plano en 3D está en la [página de la base](https://claude.ai/artifact/6FjvLk2p4zvsmJgz77Z51W), pestañas **Miner 1** y **Miner 2**.
  - **Energía sin cables:** 2 **Simple Powercell** de RFTools unidas con 2 **Powercell Card**. Funcionan entre dimensiones y dan hasta 1250 RF/t.
    - Base: `-64 85 -589`, botón **In**. Mete una tarjeta a la izquierda y otra a la derecha: la de la derecha copia el enlace.
    - Nether: `-10 76 -57`, botón **Out**, con la tarjeta copiada a la izquierda.
  - **Miner:** centro en `-12 76 -57`, frente al norte. **Gold Chest** detrás, en `-12 77 -55`, y **Auto-eject** activado.
  - **Mejoras:** 4 Speed, 8 Energy y 1 Anchor (el Anchor mantiene cargada la zona cuando te vas). Gasta unos 590 RF/t.
  - **Config:** Radi 32, Min 0, Max 127. Filtros **OreDict**: `oreNetherProsperity`, `oreNetherInferium`, `*etherDiamond` y `*etherIridium`. No uses el filtro por mod de Mystical: también se llevaría la Soulstone.
  - A su alcance hay 853 de prosperidad, 774 de Inferium, 292 de diamante y 97 de iridium: unos 42 minutos. **Terminado el 23 de diciembre:** 2678 de Inferium, 2961 de prosperidad, 292 menas de diamante y 98 de iridium. Con eso cubres la prosperidad y los diamantes de la Fase 3. Para más Inferium, muévelo a otra zona.
- [ ] **Cómo procesar:**
  - **Las menas de Mystical, pícalas; no las metas en el horno.** Al picarlas sueltan 3 o 4 cada una (7 u 8 de media con Fortune III). En el horno solo darían 1.
  - Las menas del Nether (NetherMetals), en el horno: **1 mena del Nether = 2 menas normales**. Luego dóblalas otra vez en la Enrichment Chamber.
- **Objetivo para la Fase 3:** ~650 de prosperidad, unos 60 diamantes más y **mucho Inferium**: entre 19.700 y 45.300 de esencia, según cuántos withers mates. Está explicado en la [Fase 3](04%20-%20Fase%203%20-%20Mystical%20Agriculture%20y%20Supremium.md).

## 2.2 Deep Dark: mithril
Tienes el portal porque ya completaste *Under Dark*. En los chunks explorados hay:

| Mena | Bloques |
|---|---|
| Mithril (Thermal, `thermalfoundation:ore:8`) | ~16.000 |
| Prosperidad | ~87.000 |
| Inferium | ~80.000 |
| Diamante | ~9.600 |
| Cuarzo certus | ~24.000 |
| Cuarzo certus cargado | ~2.700 |
| Yellorite (Extreme Reactors) | ~22.900 |

- [ ] Lleva **muchas antorchas** y la mejor armadura: el Deep Dark está oscuro y lleno de mobs.
- [x] **Lleva allí el Digital Miner**, junto a tu teletransportador. El plano en 3D está en la [página de la base](https://claude.ai/artifact/6FjvLk2p4zvsmJgz77Z51W), pestaña **Miner en el Deep Dark**.
  - Pica la sala: x -81 a -76, z -615 a -611, y 179 y 180, dejando el bloque `-81 179 -613`.
  - Como ha quedado: Miner en `-79 178 -614` (frente al este), Powercell en `-79 178 -612` (**Out**) y Gold Chest en `-81 179 -614`.
  - Config: Max **255**. Filtros OreDict: `oreMithril`, `oreInferium`, `oreDiamond` y `oreCertusQuartz`.
  - A su alcance: 281 de mithril, 1222 de Inferium, 396 de certus y 146 de diamante. Unos 43 minutos y 880 RF/t. **Terminado:** 3020 de Inferium, 154 de mithril (y 125 que ya te habías llevado), 147 diamantes y 584 de certus.
  - **Siguiente zona, 65 bloques al este:** Miner en `-14 178 -614` (frente al oeste), Powercell en `-14 178 -612` y Gold Chest en `-12 179 -614`. Se llega por un túnel recto en `z -613`. Borra los filtros `oreMithril` y `oreCertusQuartz`: quedan 1181 de Inferium y 133 de diamante, unos 27 minutos.
- [x] Saca **unas 180 menas de mithril** (125 son para la armadura). Al horno dan **Mana Infused Ingot** (`ingotMithril`), que es lo que piden las recetas de Mystical. Sale 1 lingote por mena: la Enrichment Chamber de Mekanism no trabaja con mithril.

## 2.3 Dimensión de minería (DIM 6) con el Mining Multitool
- [ ] Tienes el **Mining Multitool** (`portalIgniter`) en el inventario: es la recompensa del Wither. **El modpack quita su receta**, así que no lo gastes del todo: aguanta unos 20 usos.
- [ ] Fabrica **6 Portal Frame**: cada uno es **Mining Multitool + 1 Stone Brick**, sin forma. El Multitool no se consume, solo pierde 1 uso por bloque.
- [ ] Monta el marco con un hueco de **1 de ancho × 2 de alto**: 1 abajo, 2 a cada lado y 1 arriba. Las esquinas no hacen falta.
- [ ] Haz clic derecho con el Multitool en la cara de arriba del bloque de abajo. Entra y **agáchate (Shift)** para viajar. El portal de vuelta se crea solo.
  - Si no se forma, el libro del mod dice que rellenes el interior con bloques, los rompas y lo enciendas otra vez **sin pisar dentro**.
- [ ] Ahí se genera mundo normal con menas y, según la config de AE2, **es la única dimensión con meteoritos**: el overworld es Garden of Glass y está vacío.
  - Usa la **Sky Compass** que tienes guardada para encontrar los meteoritos.
  - Los meteoritos traen las **4 prensas de AE2** (calculation, engineering, logic y silicon). Las necesitas en la Fase 6.

## 2.4 Cribas nuevas: draconium y extra de prosperidad
- [ ] **End stone sin ir al End:** barril con **lava** + **polvo de glowstone** = end stone. Tienes 2899 de glowstone.
- [ ] Tritúralo con el martillo (Mechanical User + martillo de diamante) y críbalo con **malla de diamante**. Sale:
  - **Prosperidad al 52%**
  - **Draconium al 9%**: 4 trozos = 1 trozo grande → al horno = lingote de draconium
- [ ] **Netherrack triturado** con **malla de hierro**: mithril al 20%, **iridium al 9%** y prosperidad al 10%.
  - Haz **mallas de hierro**: no tienes ninguna guardada.

## 2.5 Quests de Welcome To Lite que puedes hacer ya
- [ ] **Floral Fertizer**: 1 Floral Fertilizer de Botania (JEI). Abre la línea de Botania.
- [ ] **Extra-Life**: 4 Lapis Carbon Rod (p455w0rd's Things), 2 de polvo de draconium y 1 Brew Flask de Botania. Tienes 4 Brew Flask guardados.
- [ ] **Deep Storage Unit/Tank** (recetas del modpack, llevan **iridium**). El 64k Storage Component es de AE2 ([Fase 6](07%20-%20Fase%206%20-%20Applied%20Energistics%202.md)), así que esta quest déjala para después:
  - **Quantum DSU:** 4 lingotes de iridium, 3 Vacuum Chest de EnderIO, 1 **64k Storage Component** de AE2 (`material:38`) y 1 **Logistical Sorter** de Mekanism (`MachineBlock:15`). Colocación: `I V I / I 64k I / V Sorter V` (I = iridium, V = Vacuum Chest).
  - **Quantum Tank:** 3 **Retrieval Node (Fluids)** de Extra Utilities 2 (`grocket:4`), 2 tanques de Mob Grinding Utils, 1 64k Storage Component y 3 lingotes de iridium.
  - **VSU (Simple Labels):** 3 Vacuum Chest, 1 Logistical Sorter, 1 64k Storage Component y 4 de iridium.
  - **Label** de Simple Labels (JEI).
- [ ] **To The End**: 16 de obsidiana, 10 de end stone (los haces en 2.4), 1 **Evil Tear** de Random Things y 1 **End Rod**.
  - **End Rod** (receta del modpack, salen 4): 6 de end stone, 2 Flux-Infused Obsidian Rod (Redstone Arsenal) y 1 Lavender Quartz (Botania).
  - Luego, el portal al End se monta a mano. La descripción de la quest recomienda buscar cómo se hace un "portal del End artificial".
- [ ] **The Dankest Null I a VI** (recetas del modpack):
  - Dank Null base: 4 Redstone /dank/null Panel + 4 de aluminio (con otro panel en el centro)
  - Cada nivel siguiente: el Dank Null anterior en el centro + 4 paneles del nuevo nivel (Lapis, Iron, Gold, Diamond, Emerald) + 4 de aluminio
  - Tienes **más de 4300 trozos de aluminio** en los cajones: 4 trozos hacen 1 mena, así que salen unos 1000 lingotes.
  - Los paneles, míralos en JEI.

## 2.6 Cráneos de wither
- [ ] Tienes 6. Te faltan **6 más** para los 12 de los núcleos de Supremium (Fase 3), y **3 por cada wither** que quieras matar. Cada wither suelta 2 de esencia de Supremium, así que compensa.
- [ ] Mata esqueletos wither en las fortalezas del Nether con tu **Skullfire Sword**: decapita esqueletos y lleva Looting 40.
