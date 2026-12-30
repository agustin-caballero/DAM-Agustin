# Fase 3: Mystical Agriculture → armadura Supremium (38 quests)
Vuelve al [README](README.md) · Antes: [Fase 2](03%20-%20Fase%202%20-%20Recursos%20y%20Welcome%20To%20Lite.md) · Siguiente: [Fase 4](05%20-%20Fase%204%20-%20Botania.md)

Es la fase más larga, pero da muchas quests. Recetas sacadas del código del mod (1.5.9) y de los scripts del modpack.

## 3.1 Cómo funciona de verdad (léelo antes de empezar)
Hay **dos tipos de semilla** y se confunden fácil:

| Semilla | ¿Se planta? | Para qué |
|---|---|---|
| **Crafting Seed** (Base y Tier 1 a 5) | **No** | Es un material. Sirve para las 6 quests de *Crafting Seeds* y para fabricar semillas de recursos (diamante, hierro...) |
| **Inferium Seeds** (Tier 1 a 5) | **Sí** | Dan **solo esencia de Inferium**. La de tier 1 da 1 por cosecha y la de tier 5 da 5 |

**Ninguna planta da esencia de Prudentium, Intermedium, Superium o Supremium.** Se consiguen así:
- **Convirtiendo con el Infusion Crystal:** 4 de un tier = 1 del siguiente.
- **Matando withers:** según la config, cada wither suelta **2 de esencia de Supremium**. El Ender Dragon, otras 2.

| 1 esencia de... | cuesta en Inferium |
|---|---|
| Prudentium | 4 |
| Intermedium | 16 |
| Superium | 64 |
| **Supremium** | **256** |

## 3.2 Cuánto necesitas

| Material | Solo la armadura | Toda la línea de quests | Tienes |
|---|---|---|---|
| Mithril (Mana Infused Ingot) | 125 | ~182 | 271 menas ✓ |
| Prosperidad | 500 | ~650, más los cristales | 3050 ✓ |
| Esencia de Inferium (directa) | 500 | ~660 | 3411 |
| Esencia de Prudentium | 400 | ~533 | 0 |
| Esencia de Intermedium | 300 | ~405 | 0 |
| Esencia de Superium | 200 | ~277 | 0 |
| Esencia de Supremium | 100 | ~162 (+20 de la Piedra Filosofal) | 0, más 1 lingote |
| Diamantes | 132, más 1 por cristal | igual | 632, más 173 menas del Nether ✓ |
| Cráneos de wither | 12 | 12 | 7 |
| Cuero | 60 | 60 | 204 ✓ |
| Oro | 176 | 176 | 836 ✓ |
| Esmeraldas | 24 | 24 | 235 ✓ |
| Bloques de lapislázuli | 16 | 16 | 258 ✓ |
| Estrellas del Nether | 4 | 5 | 114 ✓ |

"Toda la línea" suma las regaderas, los hornos, las Crafting Seeds y el cristal maestro. No incluye las manzanas ni el Mystical Tool Rod.

**Pasado todo a Inferium, la armadura cuesta:**

| Forma | Inferium total | Withers |
|---|---|---|
| Todo convirtiendo | ~45.300 | 0 |
| Sacando el Supremium de los withers | **~19.700** | 50 |

Puedes mezclar: **cada wither te ahorra 512 de Inferium**.

## 3.3 De dónde sacar el Inferium
- [ ] **Menas del Nether, lo mejor con diferencia.** Hay ~218.000 en lo que ya habéis explorado. Cada una suelta 3 o 4 esencias, y con Fortune III salen de media unas 7 u 8.
  - Con tu pico (Fortune III): unas **2.600 menas** si usas withers, o unas 5.900 si no.
  - El Digital Miner lo hace solo, pero sin Fortune: calcula más o menos el doble de menas.
- [ ] **Menas de prosperidad:** con unas 70 u 80 y Fortune III tienes para la armadura.
- [x] **Granja de Inferium Seeds en tu huerto.** En `-55 84 -616` tienes un **Growth Crystal Tier 3**, que acelera los cultivos en un 9×9:
  - **Farming Station** (EnderIO) en `-55 85 -616`, encima del cristal, con Diamond Hoe (Unbreaking III). Sin capacitor ya cubre 7×7. Cada hueco de semillas sirve a un cuarto del huerto. Cosecha, replanta y va llenando los huecos con las semillas extra.
  - No uses el Harvester y el Planter de MineFactory Reloaded: piden láminas de su propio plástico y las de HDPE no valen.
  - Conduits: Item desde `-64 86 -592` y Energy desde `-63 86 -598`, por y 87. En `-55 86 -616`, cara de abajo: **Extract** y **Always active**. Plano en la [página de la base](https://claude.ai/artifact/6FjvLk2p4zvsmJgz77Z51W), pestaña **Granja de Inferium**.
  - Empieza con 1 semilla de tier 3. Cada cosecha da 3 o 4 de Inferium por planta, y 1 de cada 6 da una semilla extra.
- [ ] **Mobs:** cada mob que mates tiene un 20% de soltar 1 de Inferium.

## 3.4 Farmear withers
Con tu espada de 999 de daño es viable. Cada wither te da 2 de Supremium y muchas estrellas del Nether.
- Gasta **3 cráneos + 4 de soul sand** por wither. Los cráneos son lo que más te va a limitar.
- La **Skullfire Sword** decapita esqueletos: úsala con los esqueletos wither de las fortalezas del Nether.
- **Guarda antes 12 cráneos** para los núcleos de Supremium.
- ⚠️ Con el mod **Hardcore Wither**, los withers pueden salir con mejoras y volverse más duros. Hazlo **lejos de la base** y con la Obsidiana Refinada puesta.

## 3.5 Los cristales de infusión
| Cristal | Receta | Usos |
|---|---|---|
| **Infusion Crystal** | 4 de prosperidad (esquinas) + 4 de Inferium (cruz) + 1 diamante | 1000 |
| **Master Infusion Crystal** (receta del modpack) | 4 Infusion Crystal (esquinas) + 4 de Supremium (cruz) + 1 lingote de **Terrasteel** | infinitos |

- [ ] **Haz el Maestro cuanto antes** → ✅ *Master Infusion Stone*. Además de no gastarse, convierte **bloques**: 4 bloques de un tier = 1 bloque del siguiente, 9 veces más rápido.
  - Ya tienes las 4 esencias de Supremium. Te falta el Terrasteel: adelanta esa parte de [Botania](05%20-%20Fase%204%20-%20Botania.md).
- Sin el maestro, la armadura gasta unos 15 cristales normales, o unos 7 si sacas el Supremium de withers.
- [ ] **Automatízalo** con el Crafter de EnderIO o el de RFTools, que ya tienes puestos. Son miles de crafteos.

## 3.6 Lingotes (6 quests)
| Lingote | Receta |
|---|---|
| **Base Essence Ingot** | 4 de prosperidad en cruz + 1 de mithril → ✅ *Base Mystical Ingot* (hecha) |
| **Inferium** | 4 de esencia de Inferium en cruz + Base Essence Ingot → ✅ (hecha) |
| **Prudentium, Intermedium, Superium y Supremium** | 4 esencias de ese tier en cruz + el lingote del tier anterior → ✅ una quest cada uno (hechas) |

Para la armadura necesitas fabricar, contando los que se gastan en el siguiente tier:

| Tier | Lingotes |
|---|---|
| Inferium | 105 |
| Prudentium | 84 |
| Intermedium | 63 |
| Superium | 42 |
| Supremium | 21 |

## 3.7 Crafting Seeds (6 quests)
- [x] **Base Crafting Seed:** 4 de prosperidad en cruz + 1 semilla de trigo
- [x] **Tier 1:** 4 de Inferium en cruz + la Base
- [x] **Tier 2 a 5:** 4 esencias de ese tier en cruz + la Crafting Seed anterior

Con **una sola** que vayas mejorando completas las 6. La última da una vida extra.

## 3.8 Núcleos de armadura
```
M L M
E N E
M E M
```
**M** = esencia de ese tier (×4) · **N** = núcleo anterior (en el primero, un Base Essence Ingot)

| Núcleo | L (×1) | E (×3) | Cuántos |
|---|---|---|---|
| Inferium | lingote de oro | cuero | 20 |
| Prudentium | bloque de lapislázuli | lingote de oro | 16 |
| Intermedium | bloque de oro | diamante | 12 |
| Superium | bloque de diamante | esmeralda | 8 |
| Supremium | **estrella del Nether** | **cráneo de wither** | 4 |

Hacen falta tantos porque cada núcleo se gasta al fabricar el siguiente.

## 3.9 La armadura (cadena del modpack)
Cada pieza = **pieza del tier anterior + 1 núcleo + lingotes de ese tier** (casco 4, peto 7, grebas 6, botas 4).

**Diamante** (o Terrasteel, u Obsidiana Refinada) → Inferium → Prudentium → Intermedium → Superium → **Supremium**

- [ ] Haz un set de **diamante** como base y sigue llevando la Obsidiana Refinada. La de diamante se hace rodeando la pieza de hierro con diamantes.
- [ ] Sube pieza a pieza.
- [ ] ✅ **Supremium Armor** es de tipo **fabricar**: haz las piezas de Supremium **después** de completar *Supremium Ingot*, o no contarán.
- [ ] **No encantes el set que vas mejorando hasta llegar a Supremium**: al mejorar una pieza se pierden los encantamientos. La Obsidiana Refinada que llevas puesta sí te conviene encantarla, porque no la vas a mejorar.

| Set | Armadura | Dureza por pieza | Extra |
|---|---|---|---|
| Inferium | 13 | 0,5 | |
| Prudentium | 15 | 0,75 | bonus de set |
| Intermedium | 19 | 1 | bonus de set |
| Superium | 23 | 1,25 | bonus de set |
| **Supremium** | **26** | 1,5 | **vuelo** |

## 3.10 Regaderas (Part 2 a 8) e ITB
Recetas del modpack. Las de Mystical llevan **4 lingotes del tier**, la regadera anterior y 2 piezas de Mystical (míralas en JEI).

1. [ ] Watering Can de Extra Utilities 2 (ya hecha) → **Inferium** → ✅ *Part 2*
2. [ ] → **Tiny Progressions**: 4 de estaño + 1 bone meal → ✅ *Part 3*
3. [ ] → **Prudentium** → ✅ *Part 4*
4. [ ] → **Intermedium** → ✅ *Part 5*
5. [ ] → **Tiny Progressions mejorada**: **4 de Obsidiana Refinada** + 1 Mystical Fertilizer → ✅ *Part 6*
6. [ ] → **Superium** → ✅ *Part 7*
7. [ ] → **Supremium** → ✅ *Part 8*
8. [ ] **Imaginary Time Block** → ✅ *ITB*. Es de tipo **fabricar**: hazlo después de la *Part 8*. Da una vida extra.
   - 4 Gold Casing y 2 Quibit Crystal (QuantumFlux)
   - 1 Quibit Cluster de nivel 5 (QuantumFlux)
   - 2 **Starry Emerald**: cada una lleva 4 Gaia Spirit y 1 Pixie Dust (Botania), 3 esmeraldas y 1 estrella del Nether

## 3.11 Hornos (6 quests)
Cada horno = horno anterior en el centro + **3 lingotes del tier** + **1 bloque de esencia** del tier (9 esencias) + **4 de mithril** en las esquinas.
- [x] Horno normal → Inferium
- [x] Inferium → Prudentium → Intermedium → Superium → Supremium
- [ ] **Ultimate Furnace:** Supremium Furnace en el centro, 2 lingotes de Supremium a los lados, 1 estrella del Nether arriba, 1 bloque de esencia de Supremium abajo y 4 **Wither Skeleton Charm Fragment** (Reliquary) en las esquinas. Da una vida extra y un Zenith Furnace.

## 3.12 El resto de la línea
- [x] **Esencias** (4 quests): ten a la vez 32 de Prudentium, 16 de Intermedium, 8 de Superium y 4 de Supremium.
  - **La de Supremium pide completar antes las otras tres.** Tú ya tienes 6.
- [x] **Manzanas** de Prudentium a Supremium (JEI): 4 quests
- [x] **Mystical Tool Rod** (JEI): da 4 lingotes de Soulium
- [ ] **Karat Carrots**: las 7 zanahorias de Karat Garden. Se plantan **sobre bloques de almacenamiento**, como un bloque de hierro.

## Orden que te recomiendo
1. Mithril (Deep Dark) + prosperidad e Inferium (Nether).
2. Terrasteel de Botania → **cristal maestro**.
3. Crafting Seeds, esencias y lingotes: son 16 quests casi seguidas.
4. Withers para el Supremium, en paralelo.
5. Armadura completa.
6. Regaderas y hornos.
