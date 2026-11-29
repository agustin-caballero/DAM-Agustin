# -*- coding: utf-8 -*-
"""Vídeo v2 en estilo pizarra: Entornos de Desarrollo, UT1 + IDE.
'@palabra' dentro de una lista de dibujos = lo que sigue empieza cuando la voz dice esa palabra."""
import os, sys, math
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from lib2 import *

STORY = []
add = STORY.append

# ════════════════════════ INTRO
add(S("Introducción",
  N("Hola. Vamos a repasar todo lo que entra en el examen de Entornos de Desarrollo: la unidad uno, herramientas y fases del desarrollo de software, y los entornos de desarrollo integrados.",
    [T("Entornos de Desarrollo", 960, 300, 116, INK, center=True), underline(420, 1500, 335, BLUE, 9),
     "@unidad", T("UT1 · Herramientas y fases del desarrollo", 960, 440, 54, BLUE, center=True),
     "@integrados", T("+  Entornos integrados (IDE)", 960, 520, 54, ORANGE, center=True)]),
  N("Cada idea irá con un dibujo, y al final, una chuleta con las trampas del examen.",
    ["@dibujo", *monitor(540, 620, 300, 180), T("</>", 690, 735, 76, GREEN, center=True), *gear(960, 710, 70),
     "@chuleta", *clipboard(1160, 625, 150, 190), check(1190, 735, 0.7), check(1190, 790, 0.7),
     "@trampas", *warn(1380, 650)])))

_items = ["Software", "Lenguajes", "Traductores", "Máquinas virtuales", "Fases", "Roles", "Ciclos de vida", "Metodologías", "IDE"]
_anc = ["software", "lenguajes", "traduce", "máquinas", "fases", "roles", "ciclos", "metodologías", "IDE"]
mapa = [*header("El recorrido", INK)]
for i, s in enumerate(_items):
    c, r = divmod(i, 3)
    x, y = 170 + c * 580, 330 + r * 190
    col = [BLUE, ORANGE, RED][c]
    mapa += ["@" + _anc[i], P(circle_pts(x, y, 42), col, 6), T(str(i + 1), x, y + 17, 50, col, center=True), T(s, x + 70, y + 17, 50)]
add(S(None, N("Primero veremos qué es el software y el ordenador que lo ejecuta. Luego, los lenguajes, cómo se traduce un programa y las máquinas virtuales. Después, la ingeniería del software: fases, roles, ciclos de vida y metodologías. Y al final, los IDE.", mapa)))

# ════════════════════════ 1 · EL SOFTWARE
add(S("1 · El software",
  N("¿Qué es el software? Para Pressman son tres cosas: las instrucciones, que hacen lo que queremos; las estructuras de datos, que manejan la información; y la documentación, que explica cómo funciona y cómo se usa.",
    [*header("¿Qué es el software?  (programari)"),
     "@Pressman", T("Pressman:", 110, 290, 50, BLUE),
     "@instrucciones", *doc(150, 340, 220, 260, 4, fill=BLUE), T("instrucciones", 260, 660, 42, center=True),
     "@estructuras", T("+", 480, 480, 80, center=True), *box(590, 350, 300, 240),
     *[P([(590 + 100 * k, 350), (590 + 100 * k, 590)], INK, 4, w=0.2) for k in (1, 2)],
     *[P([(590, 350 + 80 * k), (890, 350 + 80 * k)], INK, 4, w=0.2) for k in (1, 2)], T("datos", 740, 660, 42, center=True),
     "@documentación", T("+", 1000, 480, 80, center=True), *book(1270, 380, 170, 190), T("documentación", 1270, 660, 42, center=True)]),
  N("El IEEE dice lo mismo: programas, procedimientos, reglas y documentación. O sea, el software no es solo el programa. Esto cae.",
    ["@IEEE", T("IEEE:  programas + procedimientos + reglas + documentación", 110, 770, 40, BLUE),
     "@solo", *warn(1580, 290), T("¡no es solo", 1626, 450, 44, RED, center=True), T("el programa!", 1626, 505, 44, RED, center=True),
     circled(1626, 470, 175, 95)])))

add(S(None,
  N("Ahora, la máquina que ejecuta el software. Según la arquitectura de Von Neumann, el hardware tiene cuatro partes.",
    [*header("Hardware: Von Neumann  (maquinari)")]),
  N("La CPU es el cerebro: ejecuta las instrucciones. Dentro tiene la ALU, que hace los cálculos aritméticos y lógicos; la unidad de control, que lee las instrucciones y da las órdenes; y los registros, una memoria pequeñita y rapidísima, como el contador de programa.",
    ["@CPU", P(rect_pts(140, 260, 620, 330, 18)), FILL(rect_pts(140, 260, 620, 330, 18), BLUE, 0.10), T("CPU", 450, 320, 60, BLUE, center=True),
     "@ejecuta", T("ejecuta las instrucciones", 450, 545, 34, GRAY, center=True),
     "@ALU", *lbox(170, 360, 175, 110, "ALU", sub="cálculos", ts=40, ss=28),
     "@control", *lbox(362, 360, 175, 110, "UC", sub="da órdenes", ts=40, ss=28),
     "@registros", *lbox(554, 360, 180, 110, "Registros", sub="mini memoria", ts=36, ss=26)]),
  N("La memoria principal, la RAM, guarda las instrucciones y los datos del programa en ejecución. Y es volátil: si apagas, se borra.",
    ["@RAM", *lbox(1080, 260, 330, 150, "RAM", BLUE, fill=BLUE, sub="instrucciones y datos", ss=30),
     "@volátil", T("volátil", 1450, 320, 44, RED), *power(1640, 305, 26), "@apagas", T("se borra al apagar", 1450, 378, 34, RED)]),
  N("La unidad de entrada y salida se comunica con los periféricos: de entrada, como el teclado; de salida, como la pantalla; y de entrada y salida, como la tarjeta de red.",
    ["@entrada", *lbox(1080, 440, 330, 150, "E / S", ORANGE, fill=ORANGE, sub="periféricos"), P([(1245, 410), (1245, 440)], INK, 5, w=0.1),
     "@teclado", T("entrada: teclado", 1450, 480, 34), "@pantalla", T("salida: pantalla", 1450, 528, 34), "@tarjeta", T("E/S: tarjeta de red", 1450, 576, 34)]),
  N("Y los buses lo conectan todo: el de datos lleva los datos; el de direcciones, dónde leer o escribir en memoria; y el de control, las órdenes, como leer, escribir o una interrupción.",
    ["@buses", P([(450, 590), (450, 815)], INK, 5, w=0.2), P([(1245, 590), (1245, 815)], INK, 5, w=0.2),
     "@datos", P([(140, 690), (1780, 690)], BLUE, 7, w=0.5), T("bus de datos", 1500, 676, 32, BLUE),
     "@direcciones", P([(140, 752), (1780, 752)], GREEN, 7, w=0.5), T("bus de direcciones", 1500, 738, 32, GREEN),
     "@control", P([(140, 814), (1780, 814)], RED, 7, w=0.5), T("bus de control", 1500, 800, 32, RED)]),
  N("En resumen: instrucciones y datos viajan por los buses desde la RAM hasta la CPU, donde la unidad de control manda y la ALU calcula.",
    ["@viajan", *arrow((1070, 340), (775, 420), bend=0.12, color=RED, width=5), T("viajan por los buses", 920, 645, 30, RED, center=True)])))

add(S(None,
  N("Por su uso hay tres tipos de software. El de sistema hace funcionar el ordenador: el sistema operativo y los drivers.",
    [*header("Tipos de software"), "@sistema", *monitor(200, 290, 360, 240), *gear(380, 410, 70),
     T("De sistema", 380, 680, 56, BLUE, center=True), "@operativo", T("SO, drivers", 380, 740, 40, center=True)]),
  N("El de programación sirve para crear programas: editores, compiladores, depuradores… o todo junto en un IDE.",
    ["@programación", *doc(830, 280, 260, 300, 0, fill=GREEN), T("</>", 960, 470, 90, GREEN, center=True),
     T("De programación", 960, 680, 56, GREEN, center=True), "@editores", T("editores, compiladores, IDE", 960, 740, 40, center=True)]),
  N("Y el de aplicación es el que usa la gente: ofimática, gestión, diseño o videojuegos.",
    ["@aplicación", *window(1380, 290, 360, 260, fill=ORANGE), *star(1560, 440, 60, ORANGE),
     T("De aplicación", 1560, 680, 56, ORANGE, center=True), "@ofimática", T("ofimática, juegos, diseño", 1560, 740, 40, center=True)])))

# ════════════════════════ 2 · LENGUAJES
_cw = mono_x("a", 52)
_codeA = "total  =  precio  *    2;"
_codeB = "// el doble del precio"
def _mx(i, n=1):
    return 200 + _cw * (i + n / 2)
_im, _i2 = _codeA.index("*"), _codeA.index("2")
_endA = 200 + _cw * len(_codeA)
add(S("2 · Lenguajes",
  N("El ordenador solo entiende binario, y programar en ceros y unos sería una pesadilla. Por eso usamos lenguajes de programación, mucho más cercanos a nuestro idioma.",
    [*header("Lenguaje de programación"), "@binario", *monitor(1400, 240, 330, 190),
     *[T(s, 1565, 320 + i * 62, 46, GREEN, center=True) for i, s in enumerate(["0110 1001", "1100 0101"])],
     "@pesadilla", *person(230, 320, 1.1), *sweat(300, 280),
     "@lenguajes", *bubble(330, 210, 330, 92, "print('hola')", BLUE, 38), *arrow((540, 400), (1370, 340), bend=-0.08),
     T("se traduce", 960, 300, 42, BLUE, center=True)]),
  N("Cada lenguaje tiene una gramática, sus reglas, aplicada a un alfabeto de símbolos.",
    ["@gramática", *lbox(200, 505, 500, 95, "gramática", BLUE, fill=BLUE, sub="= reglas", ts=40, ss=30),
     "@alfabeto", T("+", 790, 568, 64, center=True), *lbox(880, 505, 500, 95, "alfabeto", ORANGE, fill=ORANGE, sub="= símbolos", ts=40, ss=30)]),
  N("Y en cualquier programa verás cinco elementos: identificadores, los nombres; constantes, valores que no cambian; operadores, como el más o el igual; instrucciones; y comentarios.",
    [code_line(200, 720, _codeA, 52), code_line(200, 860, _codeB, 52, GRAY),
     "@identificadores", T("identificador", _mx(0, 5), 650, 30, BLUE, center=True), P([(_mx(0, 5), 668), (_mx(0, 5), 680)], BLUE, 3, amp=0, w=0.1),
     "@constantes", T("constante", _mx(_i2), 650, 30, ORANGE, center=True), P([(_mx(_i2), 668), (_mx(_i2), 680)], ORANGE, 3, amp=0, w=0.1),
     "@operadores", T("operador", _mx(_im), 650, 30, RED, center=True), P([(_mx(_im), 668), (_mx(_im), 680)], RED, 3, amp=0, w=0.1),
     "@instrucciones", P([(200, 746), (200, 758), (_endA, 758), (_endA, 746)], GREEN, 4, w=0.3), T("instrucción", (200 + _endA) / 2, 800, 30, GREEN, center=True),
     "@comentarios", *arrow((1060, 846), (930, 846), color=GRAY, width=4, hs=18), T("comentario", 1075, 858, 34, GRAY)])))

add(S(None,
  N("Los lenguajes se clasifican por lo cerca que están de la máquina.",
    [*header("Niveles de lenguaje"), T("humano", 150, 290, 36, GRAY), *arrow((200, 820), (200, 320), color=GRAY, width=5), T("máquina", 150, 872, 36, GRAY)]),
  N("Abajo, el lenguaje máquina: ceros, unos y direcciones de memoria reales. Es el único que la CPU entiende directamente, pero es dificilísimo.",
    ["@máquina", *lbox(300, 690, 600, 150, "Máquina  (baix nivell)", RED, fill=RED, sub="0110 1001 0011"),
     "@único", T("la única que entiende la CPU", 960, 750, 40, RED), "@dificilísimo", T("dificilísimo de programar", 960, 805, 40, RED)]),
  N("En medio, el ensamblador: usa abreviaturas, los mnemotécnicos, como MOV o ADD. Cada instrucción equivale a una de máquina, y lo traduce un programa llamado ensamblador.",
    ["@ensamblador", *lbox(300, 480, 600, 150, "Ensamblador", ORANGE, fill=ORANGE, sub="MOV A, B"),
     "@mnemotécnicos", T("mnemotécnicos", 960, 540, 40, ORANGE), "@equivale", T("1 instrucción = 1 de máquina", 960, 595, 40, ORANGE)]),
  N("Y arriba, el alto nivel: cercano a nuestro idioma, se escribe y se aprende mucho más rápido. A cambio, hay que traducirlo, gasta más memoria y es algo menos eficiente.",
    ["@alto", *lbox(300, 270, 600, 150, "Alto nivel", GREEN, fill=GREEN, sub="print('hola')"),
     "@escribe", T("fácil de escribir y aprender", 960, 330, 40, GREEN), "@cambio", T("hay que traducirlo, más lento", 960, 385, 40, RED)])))

_tn = {"A": (960, 365), "B": (860, 470), "C": (1060, 470), "D": (800, 575), "E": (920, 575), "F": (1060, 575)}
def _tnode(n, color=BLUE):
    cx, cy = _tn[n]
    return [P(rect_pts(cx - 35, cy - 28, 70, 56, 8), color, 5), T(n, cx, cy + 11, 32, INK, center=True)]
def _tedge(a, b):
    (ax, ay), (bx, by) = _tn[a], _tn[b]
    return arrow((ax, ay + 32), (bx, by - 32), 0, INK, 4, 16)
_cc, _cch = class_card(1300, 330, 250, "Libro", ["título", "ISBN"], ["prestar()"], BLUE, 32)
add(S(None,
  N("Dentro del alto nivel hay distintos paradigmas. El imperativo es como una receta: instrucciones paso a paso que van cambiando variables, como en C o Python.",
    [*header("Paradigmas"), "@imperativo", T("Imperativo", 380, 290, 52, BLUE, center=True),
     "@receta", *recipe(150, 320, 460, 240, ["x = 0", "mientras x < 3:", "  x = x + 1", "mostrar(x)"], INK, 32),
     "@paso", T("paso a paso", 380, 630, 40, center=True), "@Python", T("C, Python", 380, 685, 36, GRAY, center=True)]),
  N("El estructurado usa solo secuencia, alternativa y repetición, y divide el programa en módulos: un módulo principal llama a los demás pasándoles parámetros. Ojo: si el módulo devuelve un valor es una función; si no, un procedimiento.",
    ["@estructurado", T("Estructurado", 960, 290, 52, BLUE, center=True),
     "@módulos", *_tnode("A", RED), "@principal", *_tedge("A", "B"), *_tnode("B"), *_tedge("A", "C"), *_tnode("C"),
     *_tedge("B", "D"), *_tnode("D"), *_tedge("B", "E"), *_tnode("E"), *_tedge("C", "F"), *_tnode("F"),
     "@función", T("función: devuelve valor", 960, 680, 34, GREEN, center=True),
     "@procedimiento", T("procedimiento: no devuelve", 960, 728, 34, RED, center=True)]),
  N("La orientación a objetos pone el foco en los datos. Una clase es un molde y cada objeto, una instancia. Los datos se llaman atributos y las operaciones, métodos: la clase libro tiene título e ISBN, y se puede prestar. Los objetos se comunican con mensajes. Por ejemplo: Java, {C#|C sharp} o {C++|C más más}.",
    ["@objetos", T("Objetos", 1540, 290, 52, BLUE, center=True), "@clase", *_cc,
     "@objeto", *arrow((1560, 430), (1630, 430), width=4, hs=18), *box(1640, 390, 160, 80, ORANGE, fill=ORANGE),
     T("Quijote", 1720, 442, 32, INK, center=True), T("objeto", 1720, 510, 30, ORANGE, center=True),
     "@atributos", T("atributos + métodos", 1540, 630, 36, center=True),
     "@mensajes", T("se envían mensajes", 1540, 680, 34, GRAY, center=True),
     "@Java", T("Java, C#, C++", 1540, 730, 36, GRAY, center=True)])))

def _pcard(i, title, col, icon_fn, ex):
    c, r = i % 3, i // 3
    x, y = 110 + c * 580, 240 + r * 330
    frame = [P(rect_pts(x, y, 540, 300, 14), INK, 5), FILL(rect_pts(x, y, 540, 300, 14), col, 0.10), T(title, x + 30, y + 62, 46, col)]
    return frame, icon_fn(x, y), [T(ex, x + 270, y + 268, 32, INK, bold=False, center=True)]
_f = _pcard(0, "Funcional", GREEN, lambda x, y: [T("f(x) = 2x", x + 270, y + 185, 64, GREEN, center=True)], "Haskell, Lisp")
_d = _pcard(1, "Declarativo", GREEN, lambda x, y: [*box(x + 110, y + 110, 320, 100), T("SELECT *", x + 270, y + 175, 38, INK, bold=False, center=True, font=MONO)], "SQL, HTML")
_l = _pcard(2, "Lógico", GREEN, lambda x, y: [*pill(x + 30, y + 125, 150, 56, "hecho", GREEN, 28), T("+", x + 205, y + 164, 40, center=True),
                                             *pill(x + 230, y + 125, 150, 56, "regla", GREEN, 28), *arrow((x + 392, y + 153), (x + 440, y + 153), width=4, hs=16), *bulb(x + 485, y + 150, 0.42)], "Prolog")
_e = _pcard(3, "Eventos", ORANGE, lambda x, y: [*cursor_click(x + 200, y + 128, 1.0), T("¡clic!", x + 300, y + 195, 44, ORANGE)], "JavaScript")
_r = _pcard(4, "Reactivo", ORANGE, lambda x, y: wave(x + 80, y + 170, 380, 34, TEAL), "RxJS, Flutter")
_h = _pcard(5, "Híbridos", ORANGE, lambda x, y: [*puzzle(x + 140, y + 120, 80, BLUE), *puzzle(x + 240, y + 120, 80, GREEN), *puzzle(x + 340, y + 120, 80, ORANGE)], "Python, Scala")
add(S(None,
  N("Hay más. El funcional usa funciones puras: con la misma entrada, siempre el mismo resultado. Por ejemplo, Haskell.",
    [*header("Más paradigmas"), "@funcional", *_f[0], "@misma", *_f[1], "@Haskell", *_f[2]]),
  N("El declarativo dice qué quieres, no cómo, como SQL o HTML. Y el lógico deduce respuestas de hechos y reglas, como Prolog.",
    ["@declarativo", *_d[0], *_d[1], "@SQL", *_d[2], "@lógico", *_l[0], "@hechos", *_l[1], "@Prolog", *_l[2]]),
  N("El de eventos reacciona a un clic, como JavaScript. El reactivo trabaja con flujos de datos que cambian, como RxJS. Y los híbridos mezclan varios: Python, por ejemplo.",
    ["@eventos", *_e[0], "@clic", *_e[1], "@JavaScript", *_e[2], "@reactivo", *_r[0], "@flujos", *_r[1], "@RxJS", *_r[2],
     "@híbridos", *_h[0], "@mezclan", *_h[1], "@Python", *_h[2]])))

# ════════════════════════ 3 · CÓDIGO Y TRADUCTORES
_g = flow([("Código fuente", "lo escribes tú"), ("Traductor", "compila o interpreta"), ("Código objeto", None),
           ("Enlazador", "+ bibliotecas"), ("Ejecutable", "lo ejecuta el PC")], 420, 200, ts=38, ss=28)
add(S("3 · Código y traductores",
  N("El ordenador no entiende el alto nivel, así que hay que transformar el programa. El código fuente lo escribes tú; un traductor lo convierte en código objeto; y el enlazador le añade las bibliotecas que faltan para obtener el ejecutable.",
    [*header("Fuente, objeto y ejecutable"), "@fuente", *_g[0], *person(252, 700, 0.9), "@traductor", *_g[1], *gear(606, 330, 55),
     "@objeto", *_g[2], "@enlazador", *_g[3], *chain(1314, 330), "@ejecutable", *_g[4], check(1640, 330)])))

add(S(None,
  N("Hay dos tipos de traductores. El compilador traduce todo el programa de una vez, como quien traduce un libro entero antes de publicarlo.",
    [*header("El compilador", BLUE), "@todo", *book(380, 380), T("todo el programa", 380, 720, 46, center=True),
     "@vez", *arrow((630, 500), (790, 500)), T("de una vez", 710, 450, 40, BLUE, center=True),
     P(rect_pts(820, 360, 340, 280, 18)), FILL(rect_pts(820, 360, 340, 280, 18), BLUE, 0.13),
     P([(870, 360), (840, 300), (1140, 300), (1110, 360)], INK, 6), *gear(930, 500, 62), *gear(1052, 548, 48)]),
  N("Si encuentra un error, no genera nada. Pero si todo va bien, te da un ejecutable que usas siempre, sin volver a compilar.",
    ["@error", *arrow((990, 650), (990, 770), color=RED), P([(950, 795), (1030, 875)], RED, 9), P([(1030, 795), (950, 875)], RED, 9),
     T("error = no genera nada", 1060, 850, 44, RED),
     "@bien", *arrow((1180, 500), (1360, 500)), *doc(1390, 360, 240, 300, 0, fill=GREEN), T("EXE", 1500, 500, 70, GREEN, center=True),
     P([(1450, 570), (1490, 615), (1575, 525)], GREEN, 9),
     "@siempre", P(circle_pts(1760, 470, 72, -60, 300), GREEN, 6), *head(P(circle_pts(1760, 470, 72, -60, 300))["pts"], GREEN),
     T("úsalo siempre", 1760, 610, 38, GREEN, center=True), T("sin recompilar", 1760, 658, 38, GREEN, center=True)])))

_ly = [350 + i * 77.5 for i in range(5)]
_cy = cycle(1440, 470, 185, ["leer", "traducir", "ejecutar"], ORANGE, 80, 32)
add(S(None,
  N("El intérprete, en cambio, es como un traductor simultáneo: lee un trozo, lo traduce, lo ejecuta y pasa al siguiente, sin guardar el resultado.",
    [*header("El intérprete", ORANGE), *doc(170, 280, 340, 420, 5),
     "@traductor", P(circle_pts(830, 420, 58)), P(circle_pts(830, 420, 76, 180, 180), ORANGE, 8),
     P(rect_pts(742, 410, 22, 50, 8), ORANGE, 6, w=0.2), P(rect_pts(896, 410, 22, 50, 8), ORANGE, 6, w=0.2),
     P(bez((907, 460), (902, 500), (882, 510), (862, 505)), ORANGE, 5, w=0.3),
     P(bez((722, 620), (737, 505), (923, 505), (938, 620))), T("traductor simultáneo", 830, 680, 40, ORANGE, center=True),
     "@lee", FILL(rect_pts(186, _ly[0] - 24, 310, 48, 10), YELLOW, 0.55), *_cy[0],
     "@traduce", *_cy[1], "@ejecuta", *_cy[2],
     "@siguiente", *arrow((150, _ly[0]), (150, _ly[1]), bend=0.6, color=ORANGE, width=5, hs=18),
     FILL(rect_pts(186, _ly[1] - 24, 310, 48, 10), YELLOW, 0.55),
     "@guardar", T("sin guardar el resultado", 1440, 735, 36, ORANGE, center=True)]),
  N("¿Y Java? Hace las dos cosas: compila a bytecode, y la máquina virtual de Java lo interpreta. Esto cae seguro.",
    ["@Java", *warn(110, 780, 0.8, RED), *box(220, 780, 1590, 80, RED, fill=RED, alpha=0.08),
     "@compila", T("Java: compila a bytecode", 300, 835, 44, RED), "@interpreta", T("+  la JVM lo interpreta", 860, 835, 44, RED)])))

_ph = [("Léxico", "tokens"), ("Sintáctico", "gramática"), ("Semántico", "significado"), ("Código intermedio", None), ("Optimización", None), ("Generación", "código máquina")]
_r1 = flow(_ph[:3], 250, 170, ts=46, ss=34, fill=PURPLE, color=PURPLE)
_r2 = flow(_ph[3:], 520, 170, ts=42, ss=32)
_turn = [P([(1550, 424), (1550, 470), (370, 470)], INK, 5), *head([(370, 470)] * 5 + [(370, 512)], INK, 5)]
add(S(None,
  N("La compilación tiene seis fases. Primero se analiza el código: el análisis léxico lo trocea en tokens; el sintáctico comprueba la gramática, por ejemplo, que no falte un paréntesis; y el semántico, que tenga sentido, como no sumar un texto con un número.",
    [*header("Fases de la compilación", PURPLE), "@léxico", *_r1[0], "@sintáctico", *_r1[1], "@semántico", *_r1[2]]),
  N("Después se genera un código intermedio, se optimiza para que vaya más rápido, y se genera el código máquina final.",
    ["@intermedio", *_turn, *_r2[0], "@optimiza", *_r2[1], "@final", *_r2[2]]),
  N("Truco: léxico, palabras; sintáctico, gramática; semántico, significado.",
    [*warn(110, 760, 0.9, ORANGE), T("léxico = palabras  ·  sintáctico = gramática  ·  semántico = significado", 220, 830, 42, ORANGE)])))

add(S(None,
  N("Para todo esto necesitas herramientas: un editor, desde el bloc de notas hasta {Notepad++|Notepad más más} o Sublime; un compilador o un intérprete; y, a veces, un enlazador.",
    [*header("Herramientas y el IDE"), "@editor", *doc(240, 330, 200, 240, 4), T("editor", 340, 640, 42, center=True),
     "@compilador", *gear(720, 450, 90), T("compilador", 720, 640, 42, center=True),
     "@enlazador", *chain(1100, 450, 1.4), T("enlazador", 1100, 640, 42, center=True)]),
  N("Hoy se usa un IDE, un entorno de desarrollo integrado, que lo junta todo y añade depurador, control de versiones y diseño de interfaces.",
    ["@IDE", P(rect_pts(160, 270, 1110, 420, 30), BLUE, 8), T("IDE", 1180, 345, 60, BLUE, center=True),
     "@depurador", *bug(1450, 380, 1.0), T("depurador", 1450, 500, 40, RED, center=True),
     "@versiones", T("Git", 1650, 380, 56, ORANGE, center=True), T("versiones", 1650, 440, 36, center=True),
     "@interfaces", *window(1380, 560, 330, 200), T("interfaces", 1545, 690, 38, center=True)])))

# ════════════════════════ 4 · MÁQUINAS VIRTUALES
add(S("4 · Máquinas virtuales",
  N("Una máquina virtual es un programa que se comporta como un ordenador. Hay dos tipos.",
    [*header("Máquinas virtuales")]),
  N("Las de sistema emulan un ordenador completo, y dentro instalas otro sistema operativo: VirtualBox, {VMware|uve eme güer} o {Hyper-V|Háiper uve}. Son útiles para hacer pruebas, pero consumen muchos recursos.",
    ["@sistema", *monitor(140, 270, 560, 350), T("De sistema", 420, 760, 54, BLUE, center=True),
     "@instalas", *monitor(260, 330, 320, 190, BLUE, 5), T("otro SO", 420, 440, 40, BLUE, center=True),
     "@VirtualBox", T("VirtualBox · VMware · Hyper-V", 420, 815, 36, center=True),
     "@recursos", T("¡muchos recursos!", 420, 868, 36, RED, center=True)]),
  N("Las de proceso ejecutan un solo programa y desaparecen al terminar. Su objetivo es la portabilidad: que el programa funcione en cualquier sistema. La más famosa es la JVM de Java; otras son el CLR de {.NET|punto net}, la de Python o WebAssembly.",
    ["@proceso", *lbox(1100, 260, 560, 110, "un programa", ORANGE, fill=ORANGE), T("De proceso", 1380, 760, 54, ORANGE, center=True),
     "@portabilidad", P([(1380, 370), (1380, 400)], INK, 5, w=0.1), *lbox(1100, 400, 560, 110, "máquina virtual", RED, fill=RED),
     P([(1380, 510), (1380, 540)], INK, 5, w=0.1), *[e for k, nm in enumerate(["Windows", "Linux", "macOS"]) for e in lbox(1100 + k * 190, 540, 180, 90, nm, ts=32)],
     T("portabilidad", 1380, 690, 40, GREEN, center=True),
     "@Java", T("JVM · CLR · Python · WebAssembly", 1380, 815, 36, center=True)])))

_mons = []
for i, nm in enumerate(["Windows", "Linux", "macOS"]):
    _mons.append(monitor(1440 + i * 150, 420, 120, 85, INK, 5) + [T(nm, 1500 + i * 150, 600, 32, center=True)])
add(S(None,
  N("Así se ejecuta Java. Escribes el código en un fichero {.java|punto java}.",
    [*header("Cómo se ejecuta Java", RED), *cup(900, 175, RED), "@punto", *doc(120, 360, 200, 240, 3), T("Main.java", 220, 660, 40, center=True)]),
  N("El compilador, {javac|java ce}, lo convierte en un {.class|punto class} con bytecode, que no depende del hardware ni del sistema operativo.",
    ["@compilador", *arrow((345, 480), (525, 480)), T("javac", 435, 440, 40, BLUE, center=True),
     "@class", *doc(550, 360, 200, 240, 0, fill=YELLOW), T("bytecode", 650, 500, 40, center=True), T(".class", 650, 660, 40, center=True)]),
  N("Y la JVM traduce ese bytecode a binario. Como hay una JVM para Windows, otra para Linux y otra para {macOS|mac o ese}, el mismo {.class|punto class} funciona en todos: eso es la portabilidad.",
    ["@JVM", *arrow((775, 480), (955, 480)), *box(980, 385, 260, 190, fill=RED), T("JVM", 1110, 505, 70, RED, center=True),
     "@Windows", *arrow((1265, 480), (1415, 480)), *_mons[0], "@Linux", *_mons[1], "@mac", *_mons[2],
     "@portabilidad", T("¡portabilidad!", 1590, 720, 50, GREEN, center=True)])))

# ════════════════════════ 5 · INGENIERÍA Y FASES
_scr = P([(290 + 8.5 * a + 55 * math.cos(1.3 * a), 380 + 55 * math.sin(1.9 * a)) for a in [i * 0.25 for i in range(101)]], GRAY, 4)
add(S("5 · Ingeniería y fases",
  N("Al principio, programar era artesanal: sin fases ni normas.",
    [*header("Ingeniería del software"), "@artesanal", *person(200, 330, 1.0), _scr, T("artesanal", 380, 540, 48, GRAY, center=True)]),
  N("En los años setenta llegó la crisis del software: costes mal calculados, poca productividad y mala calidad.",
    ["@crisis", *warn(590, 260), T("años 70: CRISIS", 700, 330, 52, RED),
     "@costes", *coin(630, 438, 30), T("costes mal calculados", 690, 450, 38, RED),
     "@productividad", *clock(630, 548, 30), T("poca productividad", 690, 560, 38, RED),
     "@calidad", *cracked(595, 628, 0.8), T("mala calidad", 690, 670, 38, RED)]),
  N("La solución fue tratarlo como una ingeniería. Fritz Bauer la define como aplicar principios de ingeniería para obtener software rentable, fiable y eficiente en máquinas reales.",
    ["@solución", *arrow((1085, 400), (1180, 360)), *lbox(1190, 270, 600, 150, "Ingeniería", BLUE, fill=BLUE, sub="del software"),
     "@Bauer", T("Fritz Bauer:", 1190, 500, 42, BLUE),
     "@rentable", *coin(1270, 590, 42), T("rentable", 1270, 700, 40, GREEN, center=True),
     "@fiable", *shield(1490, 590, 0.9), T("fiable", 1490, 700, 40, GREEN, center=True),
     "@eficiente", *bolt(1700, 590, 0.9), T("eficiente", 1700, 700, 40, GREEN, center=True)])))

_fs = [("1", "Análisis", "QUÉ", RED), ("2", "Diseño", "CÓMO", RED), ("3", "Implementación", "código", GRAY), ("4", "Pruebas", "errores", GRAY),
       ("5", "Explotación", "instalar", GRAY), ("6", "Mantenimiento", "cambios", GRAY)]
_fe = []
for i, (n, nm, sub, sc) in enumerate(_fs):
    x, y = 200 + i * 300, 640 - i * 50
    g = [P(circle_pts(x, y, 56), BLUE, 6), T(n, x, y + 20, 56, BLUE, center=True), T(nm, x, y + 110, 36, center=True), T(sub, x, y + 155, 32, sc, center=True)]
    if i:
        g = arrow((x - 300 + 64, y + 50 - 8), (x - 64, y + 8)) + g
    _fe.append(g)
add(S(None,
  N("Para construir software hay seis fases. La pareja clave: el análisis decide qué hacer, y el diseño, cómo hacerlo. Después vienen la implementación, las pruebas, la explotación y el mantenimiento.",
    [*header("Fases del desarrollo"), "@análisis", *_fe[0], "@diseño", *_fe[1], "@implementación", *_fe[2], "@pruebas", *_fe[3],
     "@explotación", *_fe[4], "@mantenimiento", *_fe[5]]),
  N("Y como tarea de gestión, la planificación: tareas, riesgos, recursos y plazos.",
    ["@planificación", *lbox(980, 225, 560, 100, "+ Planificación", ORANGE, fill=ORANGE, sub="tareas, riesgos, recursos, plazos", ts=40, ss=28)])))

_nf = [("fiabilidad", "fiabilidad"), ("escalabilidad", "escalabilidad"), ("extensibilidad", "extensibilidad"), ("seguridad", "seguridad"), ("mantenibilidad", "mantenibilidad")]
_nfl = []
for i, (anc, s) in enumerate(_nf):
    _nfl += ["@" + anc] + bullet_list([s], 1030, 430 + i * 52, 36, INK, ORANGE)
add(S(None,
  N("En el análisis hablas con el cliente para saber qué necesita. Y no es fácil: a veces no sabe lo que quiere, no sabe explicarlo, o cada uno entiende una cosa distinta.",
    [*header("1 · Análisis = QUÉ"), "@cliente", *person(200, 340, 1.0), T("cliente", 200, 530, 36, center=True),
     "@quiere", *bubble(250, 205, 140, 86, "¿?", INK, 40),
     "@distinta", *person(620, 340, 1.0), T("equipo", 620, 530, 36, center=True), *bubble(470, 205, 140, 86, "¿?", INK, 40, tail="right"),
     T("¡malentendidos!", 410, 610, 38, RED, center=True)]),
  N("Hay requisitos funcionales, lo que hace la aplicación, y no funcionales, cómo de bien lo hace: fiabilidad, escalabilidad, extensibilidad, seguridad y mantenibilidad.",
    ["@funcionales", T("Funcionales:", 1000, 280, 44, BLUE), T("lo que hace", 1290, 280, 40),
     "@bien", T("No funcionales:", 1000, 360, 44, ORANGE), T("cómo de bien", 1350, 360, 40), *_nfl]),
  N("Se obtienen con entrevistas, desarrollo conjunto con los usuarios o prototipos. Y el resultado es la especificación de requisitos, con diagramas de casos de uso y de clases.",
    ["@entrevistas", *pill(110, 690, 260, 70, "entrevistas", GREEN), "@conjunto", *pill(390, 690, 330, 70, "desarrollo conjunto", GREEN),
     "@prototipo", *pill(740, 690, 220, 70, "prototipo", GREEN),
     "@especificación", T("Resultado:", 1000, 735, 40, RED), T("ERS", 1000, 800, 56, RED),
     "@casos", *stick_actor(1330, 690, 1.0), P(ellipse_pts(1510, 740, 100, 40), INK, 4), T("caso de uso", 1510, 752, 28, center=True),
     "@clases", *box(1680, 690, 110, 140, width=4), P([(1680, 730), (1790, 730)], INK, 3, w=0.05), P([(1680, 780), (1790, 780)], INK, 3, w=0.05)])))

_seq = [*lbox(140, 640, 170, 56, "usuario", ts=30), *lbox(440, 640, 170, 56, "sistema", ts=30),
        P([(225, 696), (225, 860)], GRAY, 3, w=0.2), P([(525, 696), (525, 860)], GRAY, 3, w=0.2),
        *arrow((230, 740), (518, 740), width=4, hs=16), T("pide", 375, 728, 28, center=True),
        *arrow((520, 810), (232, 810), width=4, hs=16), T("responde", 375, 798, 28, center=True),
        T("diagrama de interacción", 650, 760, 34, BLUE)]
add(S(None,
  N("En el diseño se decide cómo hacerlo: las clases, las tablas de la base de datos, las pantallas. Se elige el gestor de base de datos, como MySQL u Oracle, y cada caso de uso se detalla en un diagrama de interacción.",
    [*header("2 · Diseño = CÓMO", y=150), "@clases", *box(140, 270, 260, 260), P([(140, 340), (400, 340)], INK, 5, w=0.1), P([(140, 440), (400, 440)], INK, 5, w=0.1),
     T("Clase", 270, 320, 38, center=True), T("atributos", 270, 400, 30, GRAY, center=True), T("métodos", 270, 495, 30, GRAY, center=True),
     "@tablas", *cylinder(470, 290, 200, 200, fill=BLUE), T("SGBD", 570, 420, 40, BLUE, center=True),
     "@pantallas", *window(740, 280, 230, 220), T("pantalla", 855, 420, 34, center=True),
     "@MySQL", T("MySQL · Oracle", 570, 565, 32, BLUE, center=True), "@interacción", *_seq]),
  N("En la implementación se escribe el código siguiendo normas comunes: comentarios, nombres claros, sangrado y líneas en blanco. Así es más fácil de mantener.",
    [*header("3 · Implementación", GREEN, size=68, x=1060, y=150), "@código", *box(1060, 270, 700, 380, fill=GREEN, alpha=0.08),
     T("// datos de un alumno", 1100, 335, 30, GRAY, bold=False, font=MONO), T("class Alumno {", 1100, 390, 30, bold=False, font=MONO),
     T("    int edad;", 1100, 440, 30, bold=False, font=MONO), T("    void saludar() {", 1100, 490, 30, bold=False, font=MONO),
     T("    }", 1100, 540, 30, bold=False, font=MONO), T("}", 1100, 590, 30, bold=False, font=MONO),
     "@normas", T("normas de estilo:", 1060, 720, 40, GREEN), "@comentarios", T("comentarios · nombres · sangrado", 1060, 775, 36)])))

add(S(None,
  N("Las pruebas buscan errores antes de entregar, de lo pequeño a lo grande: primero las unitarias, pieza a pieza; luego las de integración, las piezas juntas; y al final las de validación, la aplicación entera.",
    [*header("4 · Pruebas  (proves)"), "@unitarias", *box(140, 520, 120, 90, fill=BLUE), T("unitarias", 200, 670, 32, center=True),
     "@integración", *box(320, 450, 220, 160, fill=BLUE), T("integración", 430, 670, 32, center=True),
     "@validación", *box(600, 360, 340, 250, fill=BLUE), T("validación", 770, 670, 32, center=True)]),
  N("Persiguen dos cosas: verificar, que está bien construido, y validar, que es lo que el usuario quería.",
    ["@verificar", *lbox(1050, 240, 760, 130, "Verificar", BLUE, sub="¿está bien construido?", ts=42, ss=32),
     "@validar", *lbox(1050, 390, 760, 130, "Validar", GREEN, sub="¿es lo que quiere el usuario?", ts=42, ss=32)]),
  N("Hay dos técnicas. En caja blanca miras el código por dentro: caminos y bucles. En caja negra no lo miras: metes datos y compruebas lo que sale.",
    ["@blanca", *box(1060, 560, 220, 150), *gear(1170, 635, 50), T("caja blanca", 1170, 760, 36, center=True),
     "@negra", P(rect_pts(1430, 560, 220, 150, 16)), FILL(rect_pts(1430, 560, 220, 150, 16), INK, 0.85),
     *arrow((1330, 635), (1420, 635)), *arrow((1660, 635), (1760, 635)), T("caja negra", 1540, 760, 36, center=True)]),
  N("Y la trampa de examen: una prueba tiene éxito cuando encuentra un error. Luego viene la depuración: localizarlo y corregirlo.",
    ["@trampa", *bug(200, 790, 0.8), "@éxito", T("prueba con ÉXITO = encuentra un error", 290, 818, 46, RED),
     underline(290, 1110, 852, RED, 5), "@depuración", T("depuración: localizar y corregir", 1180, 818, 34, GRAY)])))

add(S(None,
  N("En la explotación se instala, configura y comprueba la aplicación en casa del cliente, con el cliente delante, y pasa a producción.",
    [*header("5 · Explotación  y  6 · Mantenimiento"), "@instala", *package(150, 330), *arrow((350, 400), (520, 400)), *house(540, 270, 260, 260),
     "@cliente", T("en casa del cliente", 470, 620, 42, center=True), "@producción", T("producción", 470, 680, 42, GREEN, center=True)]),
  N("Después llega el mantenimiento, de tres tipos. Correctivo: arreglar errores. Adaptativo: adaptarse a cambios del entorno, como un sistema operativo nuevo. Y perfectivo: añadir funciones o mejorar la velocidad o la seguridad.",
    ["@correctivo", *wrench(1000, 260), T("Correctivo", 1150, 320, 46, RED), T("arreglar errores", 1150, 370, 36),
     "@adaptativo", *arrow((1000, 500), (1090, 440), bend=0.4, color=BLUE), *arrow((1090, 520), (1000, 580), bend=0.4, color=BLUE),
     T("Adaptativo", 1150, 510, 46, BLUE), T("cambios del entorno (nuevo SO)", 1150, 560, 36),
     "@perfectivo", *star(1040, 700, 50), T("Perfectivo", 1150, 700, 46, GREEN), T("nuevas funciones y mejoras", 1150, 750, 36)])))

_acts = [("seguimiento", "seguimiento y control"), ("riesgos", "gestión de riesgos"), ("calidad", "calidad"), ("revisiones", "revisiones técnicas"),
         ("medición", "medición"), ("configuración", "configuración"), ("reutilización", "reutilización"), ("documentos", "documentos y modelos")]
_um = [*header("Actividades paraguas", TEAL), "@paraguas", *umbrella(960, 420, 330)]
for i, (anc, s) in enumerate(_acts):
    c, r = i % 4, i // 4
    _um += ["@" + anc, T(s, 250 + c * 470, 690 + r * 70, 38, INK, center=True)]
add(S(None, N("Y durante todo el proyecto hay tareas de apoyo que cubren todas las fases, las actividades paraguas: seguimiento y control, gestión de riesgos, calidad, revisiones técnicas, medición, gestión de la configuración, de la reutilización, y preparación de documentos.", _um)))

# ════════════════════════ 6 · ROLES
_R8 = [("jefe", "Jefe de proyecto", "planifica y controla"), ("expertos", "Expertos del dominio", "conocen el negocio"),
       ("analista", "Analista funcional", "modela el problema"), ("arquitecto", "Arquitecto", "divide en componentes"),
       ("diseñador", "Diseñador", "= analista orgánico"), ("programador", "Programador", "escribe el código"),
       ("pruebas", "Pruebas (QA)", "garantiza la calidad"), ("implantación", "Implantación", "instala y versiones")]
_props = [lambda x, y: clipboard(x + 60, y - 40, 60, 80), lambda x, y: briefcase(x + 58, y - 6, 76, 56), lambda x, y: magnifier(x + 80, y - 14, 22),
          lambda x, y: house(x + 58, y - 52, 86, 80), lambda x, y: pencil(x + 72, y + 22, 90), lambda x, y: laptop(x + 58, y - 22, 90, 56),
          lambda x, y: bug(x + 92, y + 6, 0.5), lambda x, y: package(x + 58, y - 34, 0.5)]
_rg = []
for i, (anc, nm, sub) in enumerate(_R8):
    c, r = i % 4, i // 4
    x, y = 290 + c * 450, 280 + r * 320
    col = [BLUE, GREEN, ORANGE, PURPLE][c]
    _rg.append(["@" + anc] + person(x, y, 0.85, col) + _props[i](x, y) + [T(nm, x, y + 160, 38, col, center=True), T(sub, x, y + 205, 30, INK, center=True)])
add(S("6 · Roles",
  N("¿Quién hace qué? El jefe de proyecto planifica y controla; es el máximo responsable. Los expertos del dominio son del cliente y conocen el negocio. El analista funcional modela el problema. Y el arquitecto divide el sistema en componentes.",
    [*header("Roles"), *sum(_rg[:4], [])]),
  N("El diseñador, o analista orgánico, hace el diseño detallado. El programador escribe el código. Pruebas, o QA, garantiza la calidad. Y el responsable de implantación instala y gestiona las versiones. Ojo: funcional y orgánico no son lo mismo.",
    [*sum(_rg[4:], []), "@funcional", T("¡funcional y orgánico no son lo mismo!", 1810, 160, 38, RED, align="right")])))

# ════════════════════════ 7 · CICLOS DE VIDA
_road_pts = bez((110, 780), (600, 620), (1200, 840), (1800, 580), 200)
def _road_y(x):
    return min(_road_pts, key=lambda p: abs(p[0] - x))[1]
_flags = []
for i, (x, nm) in enumerate([(380, "cascada"), (820, "incremental"), (1250, "evolutivo"), (1640, "ágil")]):
    col = [BLUE, GREEN, ORANGE, RED][i]
    y = _road_y(x)
    _flags.append(flag(x, y, col) + [T(nm, x + 10, y - 115, 40, col, center=True)])
add(S("7 · Ciclos de vida",
  N("Esas fases se pueden organizar de varias formas: es el ciclo de vida. Según Piattini, marca el orden de las tareas y qué cumplir para pasar a la siguiente, y elegirlo bien puede decidir el éxito. Los modelos son: cascada, incremental, evolutivo y ágil.",
    [*header("Ciclo de vida"), "@Piattini", T("orden de las tareas  +  criterios para avanzar", 110, 290, 46), T("(Piattini)", 110, 350, 36, GRAY),
     "@decidir", T("¡clave para el éxito!", 110, 420, 40, RED),
     "@modelos", P(_road_pts, GRAY, 10), "@cascada", *_flags[0], "@incremental", *_flags[1], "@evolutivo", *_flags[2], "@ágil", *_flags[3]])))

_st = stairs(["Análisis", "Diseño", "Implementación", "Pruebas", "Mantenimiento"], 110, 290)
_back = P([(555, 687), (230, 687), (230, 451), (252, 451)], RED, 4)
_cons = [("lineales", "poco realista (no es lineal)"), ("principio", "requisitos fijos desde el inicio"), ("tardío", "errores tardíos = caros"), ("final", "el cliente espera hasta el final")]
_consl = []
for i, (anc, s) in enumerate(_cons):
    _consl += ["@" + anc] + bullet_list([s], 1170, 495 + i * 50, 34, INK, RED)
add(S(None,
  N("La cascada es el modelo clásico: una fase detrás de otra, como el agua por unos escalones. Cada fase acaba con una revisión formal, y si aparece un error anterior, toca volver atrás.",
    [*header("Modelo en cascada", TEAL), "@clásico", *_st[0], *_st[1], "@detrás", *_st[2], "@agua", *_st[3], "@escalones", *_st[4],
     "@atrás", _back, *head(_back["pts"], RED, 4, 18), T("volver atrás", 250, 740, 34, RED)]),
  N("Ventaja: es fácil de entender y planificar.",
    ["@ventaja", T("Ventaja:", 1150, 290, 44, GREEN), T("fácil de entender y planificar", 1150, 345, 38)]),
  N("Problemas: los proyectos rara vez son lineales, cuesta dar todos los requisitos al principio, un error tardío sale carísimo y el cliente no ve nada hasta el final. Solo conviene si los requisitos no van a cambiar.",
    ["@problemas", T("Inconvenientes:", 1150, 430, 44, RED), *_consl, "@conviene", T("solo si los requisitos no cambian", 1150, 740, 38, TEAL)])))

_inc = []
for i in range(3):
    x, y = 110 + i * 180, 300 + i * 150
    g = [T(f"Incremento {i + 1}", x, y - 14, 32, GREEN)]
    for k, s in enumerate(["A", "D", "I", "P"]):
        g += [P(rect_pts(x + k * 95, y, 88, 70, 8), INK, 4, w=0.2), FILL(rect_pts(x + k * 95, y, 88, 70, 8), GREEN, 0.15 + 0.1 * k), T(s, x + k * 95 + 44, y + 48, 34, center=True)]
    g += [*package(x + 400, y - 10, 0.5, GREEN), T(f"entrega {i + 1}", x + 445, y + 100, 28, GREEN, center=True)]
    _inc.append(g)
_ib = [("pronto", "algo funcionando pronto"), ("opina", "feedback en cada entrega"), ("valida", "valida mientras se construye"), ("riesgos", "menos riesgos")]
_ibl = []
for i, (anc, s) in enumerate(_ib):
    _ibl += ["@" + anc] + bullet_list([s], 1100, 330 + i * 70, 40, INK, GREEN)
add(S(None,
  N("El incremental entrega el producto por partes: cada incremento es una pequeña cascada que añade funcionalidad.",
    [*header("Modelo incremental", GREEN), "@partes", *_inc[0], "@cascada", *_inc[1], "@funcionalidad", *_inc[2],
     T("A = análisis · D = diseño · I = implementación · P = pruebas", 110, 800, 30, GRAY)]),
  N("Así el cliente tiene algo funcionando pronto, opina en cada entrega y valida el sistema mientras se construye. Hay menos riesgos, y es ideal si los requisitos no están claros.",
    [*_ibl, "@ideal", T("ideal si los requisitos no están claros", 1080, 650, 38, GREEN)])))

add(S(None,
  N("Los modelos evolutivos asumen que los requisitos cambian y construyen versiones cada vez más completas. Con prototipos haces una versión de prueba para que el cliente vea cómo será, o para resolver dudas técnicas.",
    [*header("Modelos evolutivos: prototipos", ORANGE),
     "@versiones", *window(130, 360, 150, 110), *window(310, 330, 190, 140), *box(330, 390, 120, 24, GRAY, width=3),
     *window(530, 290, 240, 180), *box(550, 350, 160, 26, GRAY, width=3), *box(550, 395, 200, 26, GRAY, width=3), *box(550, 440, 90, 22, ORANGE, width=3),
     T("versiones cada vez más completas", 450, 540, 34, GRAY, center=True),
     "@prototipos", *window(900, 270, 420, 300), *box(930, 340, 180, 40, GRAY, width=3), *box(930, 400, 360, 40, GRAY, width=3), *box(930, 470, 130, 50, ORANGE, width=4),
     T("Prototipo", 1110, 630, 50, ORANGE, center=True),
     "@vea", *person(1500, 350, 0.9), T("cliente", 1500, 520, 34, center=True),
     "@dudas", *bulb(1720, 330, 0.8), T("dudas técnicas", 1720, 460, 32, center=True)]),
  N("Sirve cuando el cliente no sabe concretar. Y el prototipo puede ser de usar y tirar, o evolutivo, si acaba convirtiéndose en el sistema final.",
    ["@Sirve", T("útil si el cliente no sabe concretar", 110, 700, 40),
     "@tirar", *trash(800, 780, 1.0), T("de usar y tirar", 860, 800, 38),
     "@evolutivo", check(1240, 770, 0.8), T("evolutivo:", 1310, 760, 40, ORANGE), T("acaba siendo el sistema", 1310, 812, 36)])))

add(S(None,
  N("El modelo en espiral combina la cascada y los prototipos, y añade algo clave: el análisis de riesgos. Cada vuelta tiene cuatro pasos: planificar, analizar riesgos, desarrollar y que el cliente evalúe. Ventaja: controla los riesgos todo el proyecto. Pega: requiere mucha experiencia.",
    [*header("Modelo en espiral", ORANGE), "@espiral", P(circle_pts(900, 530, 250), ORANGE, 3, w=0.3), FILL(circle_pts(900, 530, 250), ORANGE, 0.08), *spiral(900, 530, 250, ORANGE),
     "@combina", T("cascada + prototipos", 110, 300, 40),
     "@clave", T("+ análisis de riesgos", 1250, 330, 46, RED),
     "@planificar", T("1 · planificar", 740, 255, 36, center=True), "@analizar", T("2 · riesgos", 1060, 255, 36, center=True),
     "@desarrollar", T("3 · desarrollar", 1060, 838, 36, center=True), "@evalúe", T("4 · evaluar", 740, 838, 36, center=True),
     "@ventaja", T("controla los riesgos", 1250, 600, 40, GREEN), "@pega", T("pide mucha experiencia", 1250, 670, 40, RED)])))

# ════════════════════════ 8 · METODOLOGÍAS
add(S("8 · Metodologías",
  N("Una metodología, según Maddison, es un conjunto de filosofías, fases, reglas, técnicas, herramientas y documentación.",
    [*header("Metodología", PURPLE), "@Maddison", *toolbox(130, 330, 380, 220, PURPLE), T("Maddison", 320, 610, 44, PURPLE, center=True),
     "@fases", T("fases, reglas, técnicas,", 320, 660, 30, center=True), "@herramientas", T("herramientas, documentación…", 320, 700, 30, center=True)]),
  N("Y otra pareja clave: el ciclo de vida dice qué obtener; la metodología, cómo obtenerlo.",
    ["@ciclo", *lbox(640, 270, 520, 150, "Ciclo de vida", BLUE, fill=BLUE, sub="= QUÉ"), "@metodología", *lbox(1240, 270, 520, 150, "Metodología", PURPLE, fill=PURPLE, sub="= CÓMO")]),
  N("Cada tarea da productos intermedios, que usan otras tareas, o finales, que se entregan al cliente. Y las herramientas que automatizan el desarrollo se llaman CASE.",
    ["@intermedios", T("productos intermedios", 640, 500, 40), "@finales", T("/ finales", 1060, 500, 40),
     "@CASE", *monitor(640, 545, 160, 95), *gear(720, 592, 30), T("herramientas CASE", 840, 610, 40, PURPLE)]),
  N("Han pasado por tres etapas: el desarrollo convencional, las metodologías estructuradas y las orientadas a objetos.",
    [P([(640, 740), (1780, 740)], INK, 6), *head([(1700, 740)] * 5 + [(1780, 740)], INK, 6),
     "@convencional", P(circle_pts(720, 740, 14), PURPLE, 6), T("convencional", 720, 810, 38, center=True),
     "@estructuradas", P(circle_pts(1170, 740, 14), PURPLE, 6), T("estructuradas", 1170, 810, 38, center=True),
     "@orientadas", P(circle_pts(1620, 740, 14), PURPLE, 6), T("orientadas a objetos", 1620, 810, 38, center=True)])))

_rup = flow([("Inicio", "¿es viable?"), ("Elaboración", "arquitectura y riesgos"), ("Construcción", "por iteraciones"), ("Transición", "entrega (beta)")], 440, 190, ts=42, ss=30, fill=BLUE)
add(S(None,
  N("La metodología de referencia es RUP, el Proceso Unificado de Rational, de Jacobson, Booch y Rumbaugh, los creadores de UML. Tiene dos dimensiones.",
    [*header("RUP · Proceso Unificado de Rational", BLUE, size=70), "@Jacobson", *person(1350, 215, 0.55), *person(1480, 215, 0.55), *person(1610, 215, 0.55),
     "@UML", T("creadores de UML", 1480, 330, 34, BLUE, center=True)]),
  N("En la dimensión temporal, cada ciclo tiene cuatro fases. Inicio: ¿es viable? Elaboración: arquitectura y riesgos principales. Construcción: se desarrolla por iteraciones. Y transición: se entrega al usuario, empezando por una beta. Cada fase acaba en un hito, un punto de decisión.",
    ["@temporal", T("dimensión temporal", 110, 400, 38, BLUE), "@Inicio", *_rup[0], "@Elaboración", *_rup[1], "@Construcción", *_rup[2], "@transición", *_rup[3],
     "@hito", *flag(517, 436), *flag(960, 436), *flag(1402, 436), T("hitos", 1620, 428, 34, RED)]),
  N("Y en la dimensión estática: roles o workers, actividades, artefactos, que son los productos intermedios, y flujos de trabajo o workflows.",
    ["@estática", T("dimensión estática", 110, 715, 38, PURPLE),
     "@roles", *pill(110, 740, 400, 74, "roles (workers)", PURPLE), "@actividades", *pill(540, 740, 400, 74, "actividades", PURPLE),
     "@artefactos", *pill(970, 740, 400, 74, "artefactos", PURPLE), "@flujos", *pill(1400, 740, 400, 74, "flujos (workflows)", PURPLE)])))

_chaos = P([(1240 + 60 * math.cos(a), 350 + 40 * math.sin(a * 2)) for a in [i * 0.3 for i in range(40)]], GRAY, 4)
_vals = [("personas", "personas", "procesos y herramientas"), ("software", "software que funciona", "documentación extensa"),
         ("colaborar", "colaborar con el cliente", "negociar contratos"), ("responder", "responder al cambio", "seguir un plan")]
_vv = []
for i, (anc, a, b) in enumerate(_vals):
    y = 620 + i * 72
    _vv += ["@" + anc, T(a, 160, y, 42, GREEN), T("por encima de", 700, y, 32, GRAY), T(b, 960, y, 40)]
add(S(None,
  N("Las metodologías ágiles buscan el equilibrio entre la burocracia y no tener ningún proceso. Con entregas frecuentes, pruebas continuas y el cliente siempre opinando, los cambios salen más baratos.",
    [*header("Metodologías ágiles", RED), "@equilibrio", P([(500, 440), (1420, 440)], INK, 7), P([(960, 440), (900, 520), (1020, 520), (960, 440)], INK, 6),
     "@burocracia", *doc(560, 250, 140, 170, 4), *doc(600, 270, 140, 170, 4), T("burocracia", 640, 500, 36, center=True),
     "@ningún", _chaos, T("caos", 1280, 500, 36, center=True),
     "@baratos", *coin(1600, 330, 40), T("cambios más baratos", 1600, 420, 34, GREEN, center=True)]),
  N("Sus cuatro valores: personas por encima de procesos y herramientas; software que funciona por encima de documentación; colaborar con el cliente por encima de negociar contratos; y responder al cambio por encima de seguir un plan.",
    _vv)))

_pr = [("satisfecho", "cliente satisfecho"), ("aceptar", "aceptar cambios"), ("entregar", "entregas frecuentes"), ("negocio", "negocio y desarrollo juntos"),
       ("motivados", "equipos motivados"), ("cara", "cara a cara"), ("progreso", "progreso = software que funciona"), ("ritmo", "ritmo sostenible"),
       ("excelencia", "excelencia técnica"), ("simplicidad", "simplicidad"), ("autoorganizados", "equipos autoorganizados"), ("reflexionar", "reflexionar y mejorar")]
_pe = [*header("12 principios ágiles", RED), *scroll(110, 250, 1700, 610)]
for i, (anc, s) in enumerate(_pr):
    c, r = i // 6, i % 6
    x, y = 170 + c * 840, 330 + r * 90
    _pe += ["@" + anc, T(f"{i + 1}.", x, y, 36, RED), T(s, x + 64, y, 38)]
add(S(None, N("Y doce principios. Quédate con la idea: cliente satisfecho, aceptar cambios, entregar a menudo, negocio y desarrollo juntos, equipos motivados, cara a cara, el progreso es software que funciona, ritmo sostenible, excelencia técnica, simplicidad, equipos autoorganizados y reflexionar para mejorar.", _pe)))

_xpv = ["simplicidad", "comunicación", "retroalimentación", "valentía", "respeto"]
_xpA = [*header("Programación Extrema (XP)", RED), "@Kent", T("Kent Beck", 110, 250, 40, GRAY), "@valores", T("valores:", 110, 320, 40, RED)]
for i, v in enumerate(_xpv):
    _xpA += ["@" + v, *pill(110, 350 + i * 84, 380, 64, v, RED, 32)]
_xpacts = [("planificación", "planificación: historias de usuario"), ("diseño", "diseño simple + refactorizar"), ("codificación", "codificación: pruebas primero"),
           ("parejas", None), ("pruebas", "pruebas de aceptación"), ("escuchar", "escuchar: comunicación")]
_xpB = []
_k = 0
for anc, s in _xpacts:
    if s is None:
        _xpB += ["@parejas", *monitor(1470, 520, 220, 140), *person(1440, 740, 0.7), *person(1720, 740, 0.7), T("por parejas", 1580, 870, 34, center=True)]
        continue
    _xpB += ["@" + anc] + bullet_list([s], 600, 340 + _k * 90, 38, INK, RED)
    _k += 1
add(S(None,
  N("Dos modelos ágiles famosos. La Programación Extrema, o XP, de Kent Beck, tiene cinco valores: simplicidad, comunicación, retroalimentación, valentía y respeto.", _xpA),
  N("Sus actividades: planificación con historias de usuario; diseño sencillo y refactorización; codificación con las pruebas antes que el código y programando por parejas; pruebas de aceptación del cliente; y escuchar, comunicarse siempre.", _xpB)))

_pil = [P(rect_pts(140, 300, 560, 40, 6)), FILL(rect_pts(140, 300, 560, 40, 6), BLUE, 0.2)]
for _cxp in (200, 420, 640):
    _pil += [P(rect_pts(_cxp - 35, 340, 70, 280, 4)), FILL(rect_pts(_cxp - 35, 340, 70, 280, 4), BLUE, 0.1)]
_pil += [P(rect_pts(130, 620, 580, 30, 4))]
_scy = cycle(1350, 520, 230, ["planning", "daily 15'", "review", "retro"], BLUE, 78, 30)
add(S(None,
  N("El otro es Scrum, de Jeff Sutherland, desarrollado después por Schwaber y Beedle. Se basa en tres pilares: transparencia, inspección y adaptación.",
    [*header("Scrum", BLUE), "@Sutherland", T("Jeff Sutherland", 330, 140, 38, GRAY), "@pilares", *_pil,
     "@transparencia", T("transparencia", 200, 700, 34, center=True), "@inspección", T("inspección", 420, 700, 34, center=True),
     "@adaptación", T("adaptación", 640, 700, 34, center=True), P([(880, 230), (880, 860)], GRAY, 4, w=0.3)]),
  N("Se trabaja en sprints de un mes como máximo, mejor dos semanas. Cada sprint tiene su planning; una reunión diaria de quince minutos: qué hice, qué haré y qué problemas tengo; la review, donde el cliente ve el resultado; y la retrospectiva, para mejorar.",
    ["@sprints", T("sprint", 1350, 515, 44, BLUE, center=True), T("2 semanas", 1350, 560, 32, center=True),
     "@planning", *_scy[0], "@diaria", *_scy[1], "@review", *_scy[2], "@retrospectiva", *_scy[3]])))

# ════════════════════════ 9 · IDE
_cw2 = mono_x("a", 36)
add(S("9 · IDE",
  N("Pasamos a los IDE. Un entorno de desarrollo integrado reúne todo lo necesario para programar: como mínimo, editor, compilador y depurador, y extras como los snippets, trozos de código reutilizable.",
    [*header("IDE: entorno de desarrollo integrado", BLUE, size=70), "@reúne", *toolbox(130, 340, 780, 330, BLUE),
     "@editor", T("editor", 270, 560, 38, center=True), "@compilador", T("compilador", 520, 560, 38, center=True), "@depurador", T("depurador", 770, 560, 38, center=True),
     "@snippets", T("+ snippets", 520, 750, 44, ORANGE, center=True)]),
  N("Y suelen tener resaltado de sintaxis, autocompletado, terminal, control de versiones con Git y módulos para ampliarlos.",
    ["@resaltado", *box(1000, 290, 400, 90, INK), T("int", 1025, 348, 36, PURPLE, bold=False, font=MONO), T("x =", 1025 + 4 * _cw2, 348, 36, INK, bold=False, font=MONO),
     T("5", 1025 + 8 * _cw2, 348, 36, ORANGE, bold=False, font=MONO), T(";", 1025 + 9 * _cw2, 348, 36, INK, bold=False, font=MONO),
     T("resaltado de sintaxis", 1200, 430, 32, center=True),
     "@autocompletado", *box(1040, 570, 300, 120, INK), FILL(rect_pts(1046, 630, 288, 52, 8), BLUE, 0.2),
     T("print", 1064, 615, 30, INK, bold=False, font=MONO), T("println", 1064, 668, 30, INK, bold=False, font=MONO), T("autocompletado", 1190, 750, 32, center=True),
     "@terminal", *box(1450, 290, 330, 150, INK, fill=INK, alpha=0.88), T(">_", 1490, 385, 56, GREEN, bold=False, font=MONO), T("terminal", 1615, 490, 32, center=True),
     "@Git", T("Git", 1520, 640, 64, ORANGE, center=True), T("versiones", 1520, 690, 30, center=True),
     "@módulos", *puzzle(1650, 590, 60, BLUE), *puzzle(1730, 590, 60, GREEN), T("módulos", 1720, 700, 32, center=True)])))

_lic = [*header("IDE y licencias"), P([(110, 330), (1810, 330)], INK, 4, w=0.3), T("IDE", 140, 300, 36, GRAY), T("licencia", 710, 300, 36, GRAY), T("uso", 1500, 300, 36, GRAY)]
_rows = [("VS", "VS Code", "libre (MIT) · VSCodium", "Python", BLUE, [True]),
         ("IntelliJ", "IntelliJ IDEA", "libre + de pago (gratis estudiantes)", "Java", ORANGE, [False, True]),
         ("Eclipse", "Eclipse / NetBeans", "libres", "Java", GREEN, [True]),
         ("Visual", "Visual Studio", "propietario (Community gratis)", "C# / .NET", PURPLE, [False])]
for i, (anc, a, b, c, col, locks) in enumerate(_rows):
    y = 410 + i * 110
    lk = []
    for j, op in enumerate(locks):
        lk += padlock(660 - (len(locks) - 1 - j) * 70, y - 22, op, GREEN if op else RED)
    _lic += ["@" + anc, T(a, 140, y, 44, col), *lk, T(b, 710, y, 38), T(c, 1500, y, 40, col), P([(110, y + 40), (1810, y + 40)], GRAY, 2, w=0.1)]
add(S(None, N("En clase usamos estos. VS Code es de código abierto, con licencia MIT, y {VSCodium|VS Codium} es su versión totalmente libre: para Python. IntelliJ IDEA tiene versión libre y de pago, gratis para estudiantes con el JetBrains Student Pack: para Java. Eclipse y NetBeans son libres. Y Visual Studio es propietario, con edición Community gratuita, para {C#|C sharp} y {.NET|punto net}.", _lic)))

add(S(None,
  N("Ojo con esta diferencia: VS Code, en sentido estricto, no es un IDE completo. Es un editor ligero que se adapta con extensiones y usa compiladores externos.",
    [*header("VS Code  vs  IntelliJ IDEA"), "@VS", *doc(220, 300, 220, 270, 4, fill=BLUE), T("VS Code", 420, 660, 52, BLUE, center=True),
     "@ligero", T("editor ligero y modular", 420, 715, 36, center=True),
     "@extensiones", *puzzle(480, 330, 70, BLUE), *puzzle(570, 400, 70, GREEN), *puzzle(480, 470, 70, ORANGE),
     "@externos", *gear(720, 520, 50), T("compiladores externos", 420, 765, 36, GRAY, center=True)]),
  N("IntelliJ IDEA sí es un IDE completo: refactorización avanzada, integración con Maven, Gradle y Spring, y compilador y depurador incluidos.",
    ["@IntelliJ", *toolbox(1150, 330, 520, 260, ORANGE), T("IntelliJ IDEA", 1410, 660, 52, ORANGE, center=True),
     "@refactorización", T("refactorización avanzada", 1410, 715, 36, center=True),
     "@Maven", T("Maven · Gradle · Spring", 1410, 500, 36, center=True),
     "@incluidos", check(1250, 745, 0.6), T("todo incluido", 1410, 765, 36, GREEN, center=True)])))

_k1, _w1 = keycap(150, 300, "Ctrl"); _k2, _w2 = keycap(150 + _w1 + 20, 300, "Shift"); _k3, _w3 = keycap(150 + _w1 + _w2 + 40, 300, "X")
add(S(None,
  N("Para añadir módulos en VS Code abres las extensiones con Control, Mayúsculas y X, instalas, por ejemplo, Python, {Pylance|Pailans} o {Jupyter|Yúpiter}, y desde ahí las desactivas o desinstalas.",
    [*header("Añadir y quitar módulos"), P([(960, 240), (960, 860)], GRAY, 4, w=0.3), T("VS Code", 150, 262, 44, BLUE),
     "@Control", *_k1, *_k2, *_k3, T("= extensiones", 150 + _w1 + _w2 + _w3 + 70, 348, 38, BLUE),
     "@Python", *puzzle(150, 430, 70, BLUE), T("Python", 245, 482, 38),
     "@Pailans", *puzzle(150, 530, 70, GREEN), T("Pylance", 245, 582, 38),
     "@Yúpiter", *puzzle(150, 630, 70, ORANGE), T("Jupyter", 245, 682, 38),
     "@desactivas", P(rect_pts(520, 455, 110, 54, 27), INK, 5), P(circle_pts(547, 482, 19), GRAY, 5, w=0.1), T("desactivar", 650, 495, 36),
     "@desinstalas", *trash(575, 640, 0.8), T("desinstalar", 650, 660, 36)]),
  N("En IntelliJ vas a Settings, Plugins, Marketplace, instalas por ejemplo Python o Database Tools, los activas o desactivas, y a veces reinicias el IDE.",
    [T("IntelliJ", 1010, 262, 44, ORANGE),
     "@Settings", *lbox(1010, 300, 220, 70, "Settings", ts=32), "@Plugins", *arrow((1236, 335), (1266, 335), width=4, hs=14), *lbox(1272, 300, 200, 70, "Plugins", ts=32),
     "@Marketplace", *arrow((1478, 335), (1508, 335), width=4, hs=14), *lbox(1514, 300, 276, 70, "Marketplace", ts=32),
     "@Python", *pill(1010, 430, 200, 64, "Python", ORANGE, 32), "@Database", *pill(1230, 430, 330, 64, "Database Tools", ORANGE, 32),
     "@activas", P(rect_pts(1010, 560, 110, 54, 27), INK, 5), FILL(rect_pts(1010, 560, 110, 54, 27), GREEN, 0.4), P(circle_pts(1093, 587, 19), INK, 5, w=0.1),
     T("activar / desactivar", 1140, 600, 36),
     "@reinicias", P(circle_pts(1050, 720, 34, -60, 300)), *head(P(circle_pts(1050, 720, 34, -60, 300))["pts"], INK, 5, 18), T("reiniciar el IDE", 1110, 735, 36)])))

_files = [("settings", "settings.json", "tema y formato"), ("keybindings", "keybindings.json", "atajos"), ("snippets", "snippets", "tu código")]
_fl = []
for i, (anc, nm, sub) in enumerate(_files):
    x = 150 + i * 210
    _fl += ["@" + anc, *doc(x, 300, 130, 160, 0, fill=BLUE), T(nm, x + 65, 510, 28, center=True), T(sub, x + 65, 550, 28, GRAY, center=True)]
add(S(None,
  N("Para personalizar VS Code: {settings.json|settings punto json}, para el tema y el formato; {keybindings.json|keybindings punto json}, para los atajos; tus propios snippets; y {tasks.json|tasks punto json} y {launch.json|launch punto json} para automatizar tareas, como los tests con {pytest|pai test}.",
    [*header("Personalizar"), P([(960, 240), (960, 860)], GRAY, 4, w=0.3), T("VS Code", 110, 262, 44, BLUE), *_fl,
     "@tasks", *doc(150, 620, 130, 160, 0, fill=GREEN), T("tasks.json", 215, 830, 28, center=True),
     "@launch", *doc(360, 620, 130, 160, 0, fill=GREEN), T("launch.json", 425, 830, 28, center=True),
     "@automatizar", T("automatizar", 560, 700, 40, GREEN), T("(tests con pytest)", 560, 750, 30, GRAY)]),
  N("En IntelliJ: Settings para el tema y el estilo; Live Templates, que son los snippets; Run Configurations para ejecutar y depurar; y macros y acciones al guardar.",
    [T("IntelliJ", 1010, 262, 44, ORANGE),
     "@Settings", *bullet_list(["Settings: tema y estilo"], 1030, 360, 38, INK, ORANGE),
     "@Live", *bullet_list(["Live Templates = snippets"], 1030, 450, 38, INK, ORANGE),
     "@Run", *bullet_list(["Run Configurations"], 1030, 540, 38, INK, ORANGE),
     "@macros", *bullet_list(["macros y acciones al guardar"], 1030, 630, 38, INK, ORANGE)])))

add(S(None,
  N("VS Code se actualiza solo, se controla con {update.mode|update punto mode}, las extensiones también se actualizan, y el canal Insiders trae las novedades antes.",
    [*header("Actualizaciones"), P([(960, 240), (960, 860)], GRAY, 4, w=0.3), T("VS Code", 110, 262, 44, BLUE),
     "@solo", P(circle_pts(330, 385, 70, -60, 300), BLUE, 7), *head(P(circle_pts(330, 385, 70, -60, 300))["pts"], BLUE, 7), T("automática", 330, 520, 40, center=True),
     "@update", T("update.mode", 330, 585, 34, BLUE, bold=False, center=True, font=MONO),
     "@extensiones", *puzzle(150, 630, 60, BLUE), T("extensiones también", 235, 680, 34),
     "@Insiders", *star(175, 780, 30), T("canal Insiders: novedades antes", 225, 795, 34, GREEN)]),
  N("IntelliJ se actualiza desde Help, Check for Updates, o con la Toolbox, también los plugins, y tiene canal estable y EAP, de acceso anticipado.",
    [T("IntelliJ", 1010, 262, 44, ORANGE),
     "@Help", *lbox(1010, 300, 560, 80, "Help > Check for Updates", ts=34),
     "@Toolbox", *toolbox(1010, 460, 140, 90, ORANGE), T("JetBrains Toolbox", 1180, 520, 36),
     "@plugins", *puzzle(1010, 600, 60, ORANGE), T("plugins", 1095, 650, 36),
     "@estable", *pill(1010, 730, 200, 64, "estable", GREEN, 32), "@EAP", *pill(1230, 730, 160, 64, "EAP", ORANGE, 32),
     T("acceso anticipado", 1410, 772, 30, GRAY)])))

add(S(None,
  N("Para crear un ejecutable de Python se usa {PyInstaller|Pai instaler}, con la opción {--onefile|guion guion onefile} para que salga un único archivo. Y el mismo editor vale para otros lenguajes, como JavaScript o C.",
    [*header("Generar ejecutables"), P([(960, 240), (960, 860)], GRAY, 4, w=0.3), T("VS Code · Python", 110, 262, 44, BLUE),
     "@Pai", *box(120, 300, 800, 120, INK, fill=INK, alpha=0.88), T("$ pyinstaller --onefile main.py", 150, 375, 34, (0.5, 0.95, 0.6), bold=False, font=MONO),
     "@único", *arrow((520, 440), (520, 520)), *doc(440, 530, 160, 190, 0, fill=GREEN), T("EXE", 520, 650, 44, GREEN, center=True),
     "@JavaScript", T("también JS, C…", 650, 650, 36, GRAY)]),
  N("En Java, IntelliJ genera un {.jar|punto yar} desde Build, Build Artifacts, o con Maven o Gradle, y se ejecuta con {java -jar|java guion yar}. Para un instalador está {jpackage|jota package}, y puedes usar Kotlin en el mismo proyecto.",
    [T("IntelliJ · Java", 1010, 262, 44, ORANGE),
     "@yar", *jar(1010, 300, 150, 180, "app.jar", ORANGE), "@Build", T("Build > Build Artifacts", 1200, 360, 36), T("o Maven / Gradle", 1200, 410, 34, GRAY),
     "@ejecuta", *box(1010, 520, 800, 100, INK, fill=INK, alpha=0.88), T("$ java -jar app.jar", 1040, 585, 34, (0.5, 0.95, 0.6), bold=False, font=MONO),
     "@instalador", *package(1010, 680, 0.6), T("jpackage = instalador", 1140, 735, 36),
     "@Kotlin", T("+ Kotlin", 1600, 735, 40, PURPLE)])))

_ides = []
for i, nm in enumerate(["IntelliJ", "VS Code", "Eclipse"]):
    y = 300 + i * 170
    _ides.append([*arrow((380, 520), (640, y + 50), bend=0.05), *lbox(660, y, 360, 100, nm, ts=40), *arrow((1040, y + 50), (1300, 520), bend=-0.05)])
add(S(None, N("Y para cerrar: el mismo código da el mismo resultado en cualquier IDE. Un {Main.java|main punto java} sale igual en IntelliJ, VS Code o Eclipse, porque usan el mismo JDK. Lo que importa es el compilador, no el IDE.",
    [*header("Un código, varios IDE"), "@main", *doc(150, 400, 200, 240, 4, fill=BLUE), T("Main.java", 250, 700, 40, center=True),
     "@IntelliJ", *_ides[0], "@VS", *_ides[1], "@Eclipse", *_ides[2],
     "@JDK", *lbox(1320, 440, 460, 160, "mismo resultado", GREEN, fill=GREEN, sub="(mismo JDK)"),
     "@importa", T("depende del compilador, no del IDE", 960, 860, 42, RED, center=True)])))

# ════════════════════════ REPASO FINAL
_tr = [("Análisis", "Análisis = QUÉ · Diseño = CÓMO"), ("Ciclo", "Ciclo de vida = QUÉ · Metodología = CÓMO"),
       ("funciones", "Funciones devuelven valor; procedimientos no"), ("Verificar", "Verificar = bien hecho · Validar = lo que quiere"),
       ("prueba", "Prueba con éxito = encuentra un error"), ("Caja", "Caja blanca = ves el código · negra = no"),
       ("Java", "Java: bytecode + JVM"), ("VS", "VS Code = editor · IntelliJ = IDE completo"),
       ("mantenimiento", "Mantenimiento: correctivo, adaptativo, perfectivo"), ("orgánico", "Analista orgánico = diseñador")]
_grp = []
for i, (anc, s) in enumerate(_tr):
    c, r = i // 5, i % 5
    x, y = 130 + c * 880, 300 + r * 105
    _grp.append(["@" + anc, check(x, y - 22, 0.7), T(s, x + 70, y, 34)])
add(S("Repaso final",
  N("Repaso de trampas. Análisis es el qué y diseño, el cómo; ciclo de vida, el qué, y metodología, el cómo. Las funciones devuelven valor; los procedimientos, no. Verificar es que esté bien hecho; validar, que sea lo que quiere el usuario. Y una prueba con éxito encuentra un error.",
    [*header("Chuleta final", RED), *sum(_grp[:5], [])]),
  N("Caja blanca ve el código; caja negra, no. Java compila a bytecode y la JVM lo interpreta. VS Code es un editor; IntelliJ, un IDE completo. El mantenimiento es correctivo, adaptativo o perfectivo. Y el analista orgánico es el diseñador.",
    sum(_grp[5:], [])),
  N("Repasa esta chuleta antes de entrar. ¡Mucha suerte en el examen!",
    ["@suerte", *trophy(1500, 790, 0.55), T("¡Mucha suerte!", 960, 868, 64, GREEN, center=True)])))


if __name__ == "__main__":
    here = os.path.dirname(os.path.abspath(__file__))
    work = os.path.join(here, "work")
    mode = sys.argv[1]
    if mode == "preview":
        only = [int(x) for x in sys.argv[2:]] or None
        info = build(STORY, None, work, preview_dir=os.path.join(here, "prev"), only=only)
        print(f"duración estimada: {info['duration'] / 60:.1f} min, escenas: {len(STORY)}")
        for w in info["warnings"]:
            print("ANCLA:", w)
        for si, iss in sorted(info["lint"].items()):
            for x in iss:
                print(f"LINT e{si:02d}: {x}")
    elif mode == "clip":
        a, b, out = int(sys.argv[2]), int(sys.argv[3]), sys.argv[4]
        info = build(STORY, out, work, scene_range=(a, b))
        print(f"clip {info['duration']:.1f}s")
    else:
        out = mode
        mobile = sys.argv[2] if len(sys.argv) > 2 else None
        info = build(STORY, out, work, mobile_path=mobile)
        t = info["duration"]
        print(f"duración {t / 60:.2f} min")
        idx = os.path.splitext(out)[0] + " - indice.txt"
        with open(idx, "w", encoding="utf-8-sig") as f:
            f.write(f"Duración total: {int(t // 60)}:{int(t % 60):02d}\n\n")
            for a, nm in info["chapters"]:
                f.write(f"{int(a // 60):02d}:{int(a % 60):02d}  {nm}\n")
        for a, nm in info["chapters"]:
            print(f"{int(a // 60):02d}:{int(a % 60):02d}  {nm}")
