# Fase 1: Mekanism (DisVault)
Vuelve al [README](README.md) · Siguiente: [Fase 2](03%20-%20Fase%202%20-%20Recursos%20y%20Welcome%20To%20Lite.md)

> **Para la Fase 2:** el Digital Miner que haces al final de esta fase sirve para minar solo las menas del Nether: prosperidad, Inferium, diamante e iridium. Ponle un filtro con esas menas.

Recetas sacadas del propio mod Mekanism (9.2.4) y de los scripts de tu servidor. Los nombres de los objetos están en inglés, como en el juego.
Llevas **21 de 21 quests** de *Mechanism Revolution* y el set de **Obsidiana Refinada** ya está hecho. **¡Mekanism terminado!** Ahora coloca el Digital Miner en el Nether: [Fase 2](03%20-%20Fase%202%20-%20Recursos%20y%20Welcome%20To%20Lite.md).

## Antes de empezar
- Ya tienes colocadas las 5 máquinas, en fila (z -592, y 85): Osmium Compressor, Metallurgic Infuser, Energized Smelter, Crusher y Enrichment Chamber.
- Las máquinas de Mekanism aceptan RF, así que puedes alimentarlas con tus conduits de energía de EnderIO o con el capacitor bank y el reactor.
- Te sobra casi todo:

| Material | Tienes |
|---|---|
| Redstone | 6042 |
| Osmio | 1101 |
| Hierro | 8532 |
| Carbón | 3251 |
| Oro | 836 |
| Diamantes | 96 |
| Obsidiana | 60 |
| Arena | 3410 |
| Acero | 1 (hay que hacer más) |

## Cómo funciona el infusor (lo vas a usar para todo)
Pones un objeto y un "infuso" que se va gastando:

| Infuso    | De dónde sale                                                                         |
| --------- | ------------------------------------------------------------------------------------- |
| Redstone  | 1 polvo = 10 · 1 bloque = 90 · Compressed Redstone = 80                               |
| Carbono   | 1 carbón = 10 · Compressed Carbon = 80                                                |
| Diamante  | Diamond Dust = 10 · **Compressed Diamond = 80** (1 diamante en la Enrichment Chamber) |
| Obsidiana | Obsidian Dust = 10 · Compressed Obsidian = 80                                         |

| Receta del infusor                                        | Resultado                          |
| --------------------------------------------------------- | ---------------------------------- |
| Lingote de hierro + 10 de redstone                        | **Enriched Alloy**                 |
| Lingote de osmio + 10 de redstone                         | **Basic Control Circuit**          |
| Enriched Alloy + 10 de diamante                           | **Reinforced Alloy**               |
| Reinforced Alloy + 10 de obsidiana                        | **Atomic Alloy**                   |
| Hierro + 10 de carbono → Enriched Iron, y + 10 de carbono | Steel Dust; al horno sale el acero |
| Obsidian Dust + 10 de diamante                            | Refined Obsidian Dust              |

> En las recetas de Mekanism, "alloyBasic" es **polvo de redstone**. Donde ponga "redstone" en las máquinas, es polvo de redstone.

---

## Paso 1: lo básico (quest *Circuits I*)
- [x] Coloca el Metallurgic Infuser y dale energía.
- [x] Haz **64 Enriched Alloy** (64 de hierro + redstone).
- [x] Haz **32 Basic Control Circuit** (32 de osmio + redstone) → ✅ ***Circuits I***
- [x] Haz unos **30 de acero** con el infusor (hierro + carbón dos veces, y al horno).
- [x] Funde arena en el horno: necesitas unos **40 de vidrio**.
- [x] **Steel Casing ×7**. Cada una lleva 4 de acero, 4 de vidrio y 1 de osmio (S G S / G O G / S G S).

## Paso 2: tres máquinas con 2 circuitos básicos cada una
- [x] **Enrichment Chamber** → ✅ *Enrichment Chamber*
  `Redstone C Redstone / Hierro Casing Hierro / Redstone C Redstone` (C = Basic Circuit)
- [x] **Crusher** → ✅ *Crusher*
  `Redstone C Redstone / Cubo de lava Casing Cubo de lava / Redstone C Redstone`
- [x] **Energized Smelter** → ✅ *Energized Smelter*
  `Redstone C Redstone / Vidrio Casing Vidrio / Redstone C Redstone`

## Paso 3: *Metallurgic Efficiency*
En la Enrichment Chamber:
- [x] 1 carbón → **Compressed Carbon**
- [x] 1 polvo de redstone → **Compressed Redstone**
- [x] 1 diamante → **Compressed Diamond**. Haz **6**: es el infuso de diamante para todo lo demás.
- [x] Obsidiana en el **Crusher** → Obsidian Dust → en la Enrichment Chamber → **Compressed Obsidian**. Haz **2**.
- [x] Con las 4 → ✅ ***Metallurgic Efficiency***

## Paso 4: aleaciones y circuitos (4 quests)
- [x] Enriched Alloy + diamante en el infusor → **Reinforced Alloy** → ✅ *Reinforced Core*. Haz **12**.
- [x] Reinforced Alloy + obsidiana → **Atomic Alloy** → ✅ *Atomic Core*. Haz **10**.
- [x] Circuito básico + 2 Enriched Alloy → **Advanced** → ✅ *Circuits II*
- [x] Advanced + 2 Reinforced Alloy → **Elite** → ✅ *Circuits III*
- [x] Elite + 2 Atomic Alloy → **Ultimate** → ✅ *Circuits IV*
- [x] Haz 2 Advanced Circuit más, para el Osmium Compressor.

## Paso 5: Osmium Compressor y Obsidiana Refinada
- [x] **Osmium Compressor** → ✅ *Osmium Compression*
  `Enriched Alloy C Enriched Alloy / Cubo Casing Cubo / Enriched Alloy C Enriched Alloy` (C = **Advanced** Circuit)
- [x] Obsidian Dust + diamante en el infusor → **Refined Obsidian Dust ×30**. Gastan unos 4 Compressed Diamond.
- [x] Refined Obsidian Dust en el Osmium Compressor (usa osmio como combustible) → **30 lingotes de Obsidiana Refinada**
  - 24 para la armadura, 4 para la Watering Can Part 6 y 2 para el Robit del Digital Miner
- [x] Polvo de glowstone en el Osmium Compressor → Refined Glowstone. Te quedan 29.
- [x] **Armadura de Obsidiana Refinada** (30 de armadura y 16 de dureza). Ya la llevas puesta:
	  - Casco: Steel Helmet + 5 de Obsidiana Refinada
  - Grebas: Steel Leggings + 7
  - Peto: Glowstone Chestplate → + 8 de osmio → + 8 de acero → + 8 de Obsidiana Refinada
  - Botas: LapisLazuli Boots → + 4 de Refined Glowstone → + 4 de osmio → + 4 de acero → + 4 de Obsidiana Refinada
- [x] **Encántala** en la mesa a nivel 30 y ponle un libro de **Soulbound** al peto: ver [Fase 0](01%20-%20Fase%200%20-%20Empezar%20hoy.md).

## Paso 6: energía y gases (4 quests)
Piezas que vas a necesitar:

| Pieza | Receta |
|---|---|
| **Energy Tablet** | 4 de redstone, 3 de oro y 2 Enriched Alloy |
| **Basic Gas Tank** | 4 de osmio y 4 de redstone |
| **Basic Fluid Tank** | 4 de hierro y 4 de redstone |
| **Dynamic Tank** | 4 de acero + 1 cubo = 4 tanques |

- [x] **Electrolytic Separator** → ✅ *Electrolytic Separator*
  - Primero el **Electrolytic Core**: 5 Enriched Alloy, 2 de polvo de osmio, 1 de polvo de hierro y 1 de polvo de oro. Los polvos salen del Crusher.
  - Separator: 4 de hierro, 2 de redstone, 2 Enriched Alloy y el Electrolytic Core
- [x] **Rotary Condensentrator** → ✅ *Rotary Condense*
  - 4 de vidrio, 2 circuitos básicos, Gas Tank, Energy Tablet y Fluid Tank
- [x] **Wind Generator** → ✅ *Wind Turbine*
  - 4 de osmio, 1 Enriched Alloy, 2 Energy Tablet y 1 circuito básico
- [x] **Bio Generator** → ✅ *Bio Fuel Generator*
  - 2 de redstone, 2 Enriched Alloy, 2 de **Bio Fuel**, 1 circuito y 2 de hierro
  - El Bio Fuel sale de triturar semillas en el Crusher: 1 semilla de trigo = 2 de Bio Fuel. Tienes más de 500.

## Paso 7: PRC y HDPE (2 quests)
- [x] **Pressurized Reaction Chamber ×2** → ✅ *PRC*. Cada una lleva acero, Enriched Alloy, circuitos básicos, 2 Gas Tank, 1 Dynamic Tank y **una Enrichment Chamber**. Mira la colocación exacta en JEI.
- [x] Montaje:
  1. Agua → **Electrolytic Separator** → hidrógeno y oxígeno
  2. **PRC 1:** 2 de Bio Fuel + 10 mB de agua + 100 de hidrógeno → **1 Substrate** + 100 de etileno (gas)
  3. Etileno → **Rotary Condensentrator** (de gas a líquido)
  4. **PRC 2:** 1 Substrate + 50 mB de etileno líquido + 10 de oxígeno → **1 HDPE Pellet** → ✅ *HDPE*
- [x] Dónde va cada cosa, junto a la piscina de agua. El plano en 3D está en la [página de la base](https://claude.ai/artifact/6FjvLk2p4zvsmJgz77Z51W), pestaña **Mekanism: PRC y HDPE**:

  | Máquina | Posición | Frente |
  |---|---|---|
  | Electric Pump (1 cubo, 2 Enriched Alloy, 1 Steel Casing, 3 de osmio) | -58 85 -598 | este (el agua) |
  | PRC 2 | -60 85 -598 | sur |
  | Electrolytic Separator | -61 85 -598 | sur |
  | PRC 1 | -62 85 -598 | norte |
  | Rotary Condensentrator | -63 85 -598 | norte |

  - **Los gases pasan solos** de máquina a máquina por la cara que las une.
  - **Agua:** 5 Liquid Conduit en y 86, de x -58 a x -62.
  - **Etileno:** 6 Liquid Conduit por detrás, de -64 85 -598 a -60 85 -599. En el primero, la cara del Rotary en **Extract + Always active**.
  - **PRC 1**, configuración de lados: cara de arriba en **Fluid**, y **Auto-Eject** activado en Gas.
- [x] Haz **120 pellets** (tienes 128): son 40 láminas, las de las dos mesas de ProjectE. Gastan 240 de Bio Fuel (120 semillas).
- [ ] Guarda los pellets. **3 pellets en la Enrichment Chamber = 1 HDPE Sheet**, que es más barato que en la mesa. Las láminas las necesitas para la mesa de transmutación de ProjectE.

## Paso 8: Digital Miner (última quest, hecha)
Gasta **7 Atomic Alloy** y **10 de acero**. Ya lo tienes. Piezas, en orden:

| Pieza | Receta |
|---|---|
| Steel Casing | 4 de acero, 4 de vidrio y 1 de osmio |
| Energy Tablet ×2 | cada una: 4 de redstone, 3 de oro y 2 Enriched Alloy |
| Teleportation Core ×2 | cada uno: 4 de lapislázuli, 2 Atomic Alloy, 2 de oro y 1 diamante |
| Logistical Sorter ×2 | cada uno: 7 de hierro, 1 pistón y 1 circuito |
| Personal Chest | 5 de acero, 1 de vidrio, 2 cofres y 1 circuito |
| Robit | 1 de acero, 2 Energy Tablet, 1 Atomic Alloy, 2 de Obsidiana Refinada y el Personal Chest |
| **Digital Miner** | 2 Atomic Alloy, 1 circuito, 2 Logistical Sorter, el Robit, 2 Teleportation Core y 1 Steel Casing → ✅ *Digital Mining* |

---

### Resumen de lo que gasta toda la fase
Aproximadamente (los pasos 1 a 5 ya los has pagado):

| Material | Cantidad |
|---|---|
| Hierro | 120 |
| Redstone | 200 |
| Osmio | 80 |
| Acero | 60 |
| Diamantes | 10 |
| Obsidiana | 35 |
| Oro | 30 |
| Vidrio | 40 |
| Semillas de trigo | 10 |
| Cubos | 2 de lava y 3 vacíos |

Todo gastado ya. Si necesitas más acero, se fabrica en el mismo infusor.
