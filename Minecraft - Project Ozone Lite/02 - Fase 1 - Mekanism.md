# Fase 1: Mekanism (DisVault)
Vuelve al [README](README.md) · Siguiente: [Fase 2](03%20-%20Fase%202%20-%20Recursos%20y%20Welcome%20To%20Lite.md)

> **Para la Fase 2:** el Digital Miner que haces al final de esta fase sirve para minar solo las menas del Nether: prosperidad, Inferium, diamante e iridium. Ponle un filtro con esas menas.

Recetas sacadas del propio mod Mekanism (9.2.4) y de los scripts de tu servidor. Los nombres de los objetos están en inglés, como en el juego.
**18 quests** de *Mechanism Revolution*, más el set de **Obsidiana Refinada**.

## Antes de empezar
- En el mundo **no tienes ninguna máquina de Mekanism colocada**. El **Metallurgic Infuser** está guardado como objeto en tus cofres: sácalo y colócalo.
- Las máquinas de Mekanism aceptan RF, así que puedes alimentarlas con tus conduits de energía de EnderIO o con el capacitor bank y el reactor.
- Te sobra casi todo:

| Material | Tienes |
|---|---|
| Redstone | 4035 |
| Osmio | 869 |
| Hierro | 6404 |
| Carbón | 3152 |
| Oro | 567 |
| Diamantes | 90 |
| Obsidiana | 81 |
| Arena | 3546 |
| Acero | 34 (hay que hacer unos 30 más) |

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
- [ ] Enriched Alloy + diamante en el infusor → **Reinforced Alloy** → ✅ *Reinforced Core*. Haz **12**.
- [ ] Reinforced Alloy + obsidiana → **Atomic Alloy** → ✅ *Atomic Core*. Haz **10**.
- [ ] Circuito básico + 2 Enriched Alloy → **Advanced** → ✅ *Circuits II*
- [ ] Advanced + 2 Reinforced Alloy → **Elite** → ✅ *Circuits III*
- [ ] Elite + 2 Atomic Alloy → **Ultimate** → ✅ *Circuits IV*
- [ ] Haz 2 Advanced Circuit más, para el Osmium Compressor.

## Paso 5: Osmium Compressor y Obsidiana Refinada
- [ ] **Osmium Compressor** → ✅ *Osmium Compression*
  `Enriched Alloy C Enriched Alloy / Cubo Casing Cubo / Enriched Alloy C Enriched Alloy` (C = **Advanced** Circuit)
- [ ] Obsidian Dust + diamante en el infusor → **Refined Obsidian Dust ×30**. Gastan unos 4 Compressed Diamond.
- [ ] Refined Obsidian Dust en el Osmium Compressor (usa osmio como combustible) → **30 lingotes de Obsidiana Refinada**
  - 24 para la armadura, 4 para la Watering Can Part 6 y 2 para el Robit del Digital Miner
- [ ] Polvo de glowstone en el Osmium Compressor → Refined Glowstone, si te falta. Tienes 42.
- [ ] **Armadura de Obsidiana Refinada** (30 de armadura y 16 de dureza):
  - Casco: Steel Helmet + 5 de Obsidiana Refinada
  - Grebas: Steel Leggings + 7
  - Peto: Glowstone Chestplate → + 8 de osmio → + 8 de acero → + 8 de Obsidiana Refinada
  - Botas: LapisLazuli Boots → + 4 de Refined Glowstone → + 4 de osmio → + 4 de acero → + 4 de Obsidiana Refinada
  - Ponle tus 2 libros de **Soulbound** y encanta Protection a nivel 30.

## Paso 6: energía y gases (4 quests)
Piezas que vas a necesitar:

| Pieza | Receta |
|---|---|
| **Energy Tablet** | 4 de redstone, 3 de oro y 2 Enriched Alloy |
| **Basic Gas Tank** | 4 de osmio y 4 de redstone |
| **Basic Fluid Tank** | 4 de hierro y 4 de redstone |
| **Dynamic Tank** | 4 de acero + 1 cubo = 4 tanques |

- [ ] **Electrolytic Separator** → ✅ *Electrolytic Separator*
  - Primero el **Electrolytic Core**: 5 Enriched Alloy, 2 de polvo de osmio, 1 de polvo de hierro y 1 de polvo de oro. Los polvos salen del Crusher.
  - Separator: 4 de hierro, 2 de redstone, 2 Enriched Alloy y el Electrolytic Core
- [ ] **Rotary Condensentrator** → ✅ *Rotary Condense*
  - 4 de vidrio, 2 circuitos básicos, Gas Tank, Energy Tablet y Fluid Tank
- [ ] **Wind Generator** → ✅ *Wind Turbine*
  - 4 de osmio, 1 Enriched Alloy, 2 Energy Tablet y 1 circuito básico
- [ ] **Bio Generator** → ✅ *Bio Fuel Generator*
  - 2 de redstone, 2 Enriched Alloy, 2 de **Bio Fuel**, 1 circuito y 2 de hierro
  - El Bio Fuel sale de triturar semillas en el Crusher: 1 semilla de trigo = 2 de Bio Fuel. Tienes más de 500.

## Paso 7: PRC y HDPE (2 quests)
- [ ] **Pressurized Reaction Chamber ×2** → ✅ *PRC*. Cada una lleva acero, Enriched Alloy, circuitos básicos, 2 Gas Tank, 1 Dynamic Tank y **una Enrichment Chamber**. Mira la colocación exacta en JEI.
- [ ] Montaje:
  1. Agua → **Electrolytic Separator** → hidrógeno y oxígeno
  2. **PRC 1:** 2 de Bio Fuel + agua + hidrógeno → **Substrate** + etileno (gas)
  3. Etileno → **Rotary Condensentrator** (de gas a líquido)
  4. **PRC 2:** Substrate + etileno líquido + oxígeno → **HDPE Pellet** → ✅ *HDPE*
- [ ] Guarda los pellets. **3 pellets en la Enrichment Chamber = 1 HDPE Sheet**, que es más barato que en la mesa. Las láminas las necesitas para la mesa de transmutación de ProjectE.

## Paso 8: Digital Miner (última quest)
Es lo más caro: **7 Atomic Alloy** en total. La quest *Digital Mining* pide antes *Atomic Core*.

| Pieza | Receta |
|---|---|
| Teleportation Core ×2 | cada uno: 4 de lapislázuli, 2 Atomic Alloy, 2 de oro y 1 diamante |
| Logistical Sorter ×2 | cada uno: 7 de hierro, 1 pistón y 1 circuito |
| Personal Chest | 5 de acero, vidrio, cofre y circuito |
| Robit | acero, 2 Energy Tablet, 1 Atomic Alloy, 2 de Obsidiana Refinada y el Personal Chest |
| **Digital Miner** | 2 Atomic Alloy, 1 circuito, 2 Logistical Sorter, el Robit, 2 Teleportation Core y 1 Steel Casing → ✅ *Digital Mining* |

---

### Resumen de lo que gastas
Aproximadamente:

| Material | Cantidad |
|---|---|
| Hierro | 120 |
| Redstone | 200 |
| Osmio | 80 |
| Acero | 60 (tienes 34) |
| Diamantes | 10 |
| Obsidiana | 35 |
| Oro | 30 |
| Vidrio | 40 |
| Semillas de trigo | 10 |
| Cubos | 2 de lava y 3 vacíos |

Te sobra de todo menos el acero, que se fabrica en el mismo infusor.
