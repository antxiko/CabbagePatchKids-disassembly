# Por dentro

## Empezar

El desensamblado comentado de **Cabbage Patch Kids** (Konami, RC-716, 1984), el
cartucho MSX de 16 KB. Todo lo que hay aquí sale del binario y se vuelve a
generar desde él.

### Lo que hace falta

- **Python 3** (sin paquetes de fuera)
- **pasmo**, para reensamblar
- **z80dasm**, sólo para los nemónicos
- el cartucho, que este repositorio **no distribuye**

Va en la raíz como `cabbagepatch.rom`, 16.384 bytes, sha256

    114945c770531db3ae61eb330d7ed870a3c00d3a90db2a29a4c134135c2c0707

y `make comprueba` lo verifica.

### La prueba que decide

    make verify

Reensambla `src/cabbagepatch.asm` con pasmo y compara el resultado, byte a
byte, con el cartucho. Si dice `OK: reproducible byte a byte`, el listado no se
ha inventado nada.

### Lo que el reensamblado NO puede cazar

Un listado puede reensamblar perfectamente y estar mal: si unos dibujos se leen
como instrucciones, los bytes no cambian, sólo lo que se dice de ellos. Por eso
van tres comprobaciones más, todas colgadas de `make sanity`:

- **ningún rango declarado como datos puede salir como código**
  (`check_trace.py` y `check_datos_como_codigo.py`, que cruza los 143 rangos
  declarados contra el trazado);
- **ningún punto de entrada puede caer dentro de uno** (`check_entradas.py`): si
  las dos cosas están declaradas a la vez, una de las dos es falsa;
- **ni un byte sin asignar** (`presupuesto.py`). Hoy dice **16.384 de 16.384,
  100 %**.

### Todo lo que se puede ejecutar

    make            # trazado, listado, verify y los tests
    make listado    # regenera src/cabbagepatch.asm desde las anotaciones
    make sanity     # lo que el reensamblado no cubre
    make densidad   # cuánto está comentado, rutina a rutina
    make imagenes   # redibuja los PNG de docs/imagenes desde la ROM
    make web        # regenera esta web
    make test       # los tests

Y uno más, que es de este cartucho:

    python3 tools/repasa_el_porte.py

Las anotaciones **vienen portadas de otro cartucho** —ver
[Hallazgos](CURIOSIDADES.html)— y ésa es su guardiana: comprueba que ninguna
dirección citada en un comentario sea un resto, que el otro juego no se nombre
donde no toca, y lista todos los comentarios idénticos a los del hermano que
estén sobre otra instrucción.

### Qué hay aquí

- `src/cabbagepatch.asm` — el listado; generado, no editado a mano
- `src/cabbagepatch.notes` — las anotaciones, ancladas a direcciones
- `src/cabbagepatch.entries` — los puntos de entrada, cada uno justificado
- `src/cabbagepatch.nocode` — las tablas de despacho, que el trazador no debe
  leer como código
- `docs/` — esta web, en inglés y en castellano
- `tools/` — el trazador, el generador del listado, los recorredores de
  formatos y las herramientas de dibujo

## El cartucho

16.384 bytes con la cabecera de siempre: `AB` en `0x4000`, `INIT` en `0x404F`,
y STATEMENT, DEVICE y TEXT a cero. La BIOS lo mapea en la **página 1**
(0x4000-0x7FFF) y salta a `INIT` al terminar de arrancar.

### El mapa de memoria

| | |
|---|---|
| 0x4000-0x7FFF | el cartucho |
| 0xE000-0xE3FF | la RAM del juego, que `INIT` borra |
| 0xE400 | la pila |

Del cartucho, **7.981 bytes son código** (4.038 instrucciones) y **8.403 son
datos**, en 143 rangos con nombre. No sobra nada.

### Lo que se le dice al VDP

Los ocho registros están en `0x44F1` y `0x44D7` los copia a `0xE038` antes de
mandarlos:

| registro | valor | qué significa |
|---|---|---|
| R0 | 0x02 | SCREEN 2 |
| R1 | 0xE2 | 16K, pantalla encendida, interrupciones y sprites de 16x16 |
| R2 | 0x0E | tabla de nombres en 0x3800 |
| R3 | 0x7F | tabla de colores en 0x0000 |
| R4 | 0x07 | tabla de patrones en 0x2000 |
| R5 | 0x76 | atributos de sprite en 0x3B00 |
| R6 | 0x03 | patrones de sprite en 0x1800 |
| R7 | 0xE1 | borde negro |

### Cómo se guardan los dibujos

De tres maneras, y el listado usa las tres para recorrer los datos y saber
dónde acaba cada bloque:

**Por rachas**, que descomprime `RLE_A_VRAM` (0x4D24). Un byte de cuenta: el
cero acaba, una cuenta con el bit 7 puesto copia esos bytes tal cual, y sin él
repite el byte siguiente esas veces. Entrando por `0x4D24` el flujo trae
delante su propia dirección de VRAM, de dos bytes; entrando por `0x4D28` la
dirección viene en DE.

**Copias tal cual**, `0x4502`, con HL, DE y BC.

**Copias espejadas**, `0x6DC1`: lo mismo, pero cada byte entra con sus ocho
bits al revés, así que un dibujo sirve para una cosa y para la misma mirando al
otro lado. Cuenta con B, y una de las llamadas carga `ld bc,0x0018`, que deja B
a cero: esa copia son 256 bytes, no 24.

### La fuente

48 glifos de ocho bytes en `0x4A37`. **El código de tile ES el ASCII**, así que
van del 0x30 (`0`) al 0x5F, y `0x4635` los repite en los tres tercios de la
pantalla para poder escribir en cualquier sitio.

![La fuente](../imagenes/fuente.png)

Detrás de la Z hay cinco celdas que no son letras: la palabra `with` que el
menú necesita para «1PLAYER with JOYSTICK», y las dos flechas del cursor.

### Las listas que dibujan

Dos formatos, los dos listas de códigos de tile:

- `PINTA_LISTA` (0x45E7) lee una dirección de VRAM y luego códigos de tile
  hasta un 0xFF; un 0xFE por medio empieza otra vez en otro sitio. Es lo que
  pinta los rótulos.
- El **motor de rótulos**, `MOTOR_DE_ROTULOS` (0x59BC), coge sus tres
  argumentos de los **seis bytes que van detrás de su propio call** —una lista,
  unos tiles y una dirección de VRAM— y vuelve por detrás de ellos. La lista es
  una tira de cuentas: con el bit 7, esas casillas con un solo tile; sin él,
  esos tiles copiados uno a uno; 0x80 empieza otra dirección y 0 acaba.

## El código

### Todo pasa dentro de la interrupción

`INIT` (0x404F) pone la pila en 0xE400, borra 0xE000-0xE3FF, escribe
`jp 0x402C` en el gancho H.KEYI, prepara el VDP y el PSG, carga la fuente y cae
en un `jr $` en 0x4080. De ahí no sale nunca.

A partir de ese momento la interrupción es el programa. Cada fotograma:

1. toca el sonido —siempre, aunque el fotograma anterior se haya alargado—,
2. lee los mandos, si hay partida en marcha,
3. ejecuta **un paso** del estado que diga `0xE000`.

`0xE005` es el candado. Mientras un paso está corriendo está puesto, y si la
interrupción siguiente llega antes de que acabe, sólo mueve la música y se va
(`0x404C`). El juego se ralentiza; no se atropella.

### El despachador, y la tabla detrás del CALL

`DESPACHA` (0x4082) es el de Konami: se le llama con el índice en A y la tabla
se la encuentra él solo.

```
add a,a
pop hl          ; la direccion de retorno ES la tabla
call HL_MAS_A
ld e,(hl) / inc hl / ld d,(hl)
ex de,hl
jp (hl)
```

Nunca vuelve al `call`. Lo usan cinco tablas:

| tabla | entradas | qué elige |
|---|---|---|
| 0x4144 | 20 | el estado del juego (`0xE000`) |
| 0x41F8 | 6 | los pasos del menú (`0xE001`) |
| 0x6016 | 17 | el estado del jugador (`0xE138`) |
| 0x785D | 4 | la acción en la pantalla de elegir muñeco |
| 0x7960 | 4 | la misma en la del nombre |

Cada una cierra clavada contra su destino más bajo, y eso es lo que da su
tamaño. Van declaradas en `src/cabbagepatch.nocode` para que el trazador no se
meta dentro: leídas como instrucciones darían cobertura falsa.

### Y lo que corre DESPUÉS del estado

Como el despachador no vuelve, lo que tenga que correr detrás hay que dejarlo
en la pila antes. `PASO_DEL_JUEGO` (0x4128) carga HL con `0x4735` si hay
partida y con `0x40C1` si no, y hace `push hl`: el `ret` del estado aterriza
ahí.

- `0x4735` hace parpadear el rótulo `1P`/`2P`, uno de cada 32 fotogramas.
- `0x40C1` es el del menú: una tecla lleva al título con el menú puesto (estado
  5), y allí el disparo elige la opción sobre la que esté el cursor
  (`0xE042`), por los cuatro bytes de `0x4124`.

### Los estados del jugador

Diecisiete, en la tabla de `0x6016`, con seis huecos que son `0x0000` y no se
usan. Andando, en el aire, en el columpio, en el trampolín, sobre el tronco, la
meta, la fase superada, hundiéndose, le han dado. El de que le den
(`LE_HAN_DADO`, 0x6328) apaga cuatro bits de la tabla de patrones —la cara
cambia— y pasa al estado 16 con su sonido.

Los saltos y las caídas salen de una **tabla de incrementos leída de ida y de
vuelta**: la misma lista, recorrida en un sentido restando y en el otro
sumando, es la subida y la bajada, y los bytes 0xFE y 0xFF son lo que la hace
dar la vuelta y lo que la acaba (`0x5BC4` y compañía).

### El sonido

El reproductor es el de tres canales de la casa, en `0x7AA0`, con **once bytes
por canal** desde `0xE010`, `0xE01B` y `0xE026`. `SONIDO` (0x7A08) pide un
número: por debajo de 0x0D es un efecto y ocupa un canal; de 0x0F en adelante
es música y ocupa tres. El número es además la **prioridad**: a un canal que ya
esté sonando algo de número igual o mayor no se le pisa (`0x7A2F`).

Las notas son un nibble cada una, con `0xFn` para cambiar de octava y `0xDn`
para fijar el volumen, y los doce periodos de una octava están en `0x7BFF`; las
octavas de abajo son ese periodo doblado, una vez por octava (`add hl,hl`).

### La instrucción que el Z80 no tiene

`DESPLIEGA`, el desplegador de dibujos, necesita `ld (IX+A),B` —un
desplazamiento que cambia— y el Z80 sólo admite el fijo, dentro del opcode. Así
que el cartucho escribe ese byte en marcha: siete bytes copiados a la RAM en
`0xE5F8` que hacen `ld (0xE5FD),a` y luego `ld (ix+00h),b`, donde `0xE5FD` es
justo el operando de esa segunda instrucción. Es el único código del cartucho
que no corre desde la ROM.

## En el emulador

Las imágenes de la galería están dibujadas desde la ROM, sin emulador. Esta
página es lo otro: lo que se comprobó **haciendo correr el cartucho**, que es la
única manera de saber que una pantalla existe y que se ve como el código dice.

El arnés es `tools/omsx_capturas.tcl`, sobre una Philips VG-8020 —un MSX1 real
de la época— con el cartucho puesto en la línea de órdenes:

```
CPK_OUT=work/shots CPK_TECLAS="16 BARRA;19 ABAJO;23 FOTO" \
  openmsx -machine Philips_VG_8020 -cart cabbagepatch.rom \
          -script tools/omsx_capturas.tcl
```

`CPK_TECLAS` es una lista de parejas `segundo tecla`, y `FOTO` dispara una
captura. Las teclas se pulsan en la **matriz del teclado**, no se teclean: con
`type` se escribiría la palabra.

### Lo que dejó cerrado

- **Las dos pantallas de preparación son lo que dice el código.** La primera
  enseña el muñeco dentro de un marco verde con las cuatro teclas debajo
  —`FORWARD`, `BACKWARD`, `CURSOR`, `END`—, que son exactamente las cuatro
  acciones en las que `0x79BA` convierte una pulsación. La segunda añade
  `--NAME--` y el nombre.
- **El nombre de fábrica es ANNA LEE**, y está en pantalla antes de tocar nada.
- **El parque se llama BABYLAND PARK**, y los bebés crecen en repollos. El
  cartel son los diecisiete tiles de `0x6BE5`.
- **El título acredita `© OAA,INC. 1983`**, que no es lo mismo que el
  `©KONAMI 1984` de la pantalla de juego.

### Dos trampas que costaron una captura cada una

- Lanzado con `-script`, openMSX arranca con el renderer *uninitialized* y
  `screenshot` devuelve un PNG en negro con rc=0. Hay que encenderlo a mano con
  `set renderer SDLGL-PP`.
- Con `set throttle off` la máquina corre a toda pastilla y el renderer se
  salta los cuadros, así que la captura hay que pedirla con el acelerador
  **puesto** y con `after realtime`, que es reloj de pared.

### Y una cosa que el emulador no daba

Llegar a la pantalla del nombre a base de teclas no funciona si la opción
elegida en el menú es de joystick, porque entonces el juego lee el joystick y
el teclado no cuenta. En vez de pelearse con eso, el paso del menú se empuja a
mano —`CPK_POKE="30 0xE001 4"` escribe ese byte en ese segundo—, que es lo
mismo que hace el juego al avanzar, sólo que sin esperar a acertar con la
tecla.

## Código compartido con otros cartuchos de Konami

Este desensamblado se ha comparado, instrucción por instrucción, con
todos los demás de Konami de la serie. Cuenta un bloque cuando las
mismas instrucciones, al menos seis desde una etiqueta hasta su `ret`
o su salto sin condición, están en los dos cartuchos; las direcciones
no se miran, porque cambian de un cartucho a otro. De los otros 57,
**47** tienen al menos un bloque en común con este; estos son los
que más comparten:

| Cartucho | Bloques | Instrucciones | Por ejemplo (aquí = allí) |
|---|---:|---:|---|
| [Athletic Land](https://antxiko.github.io/AthleticLand-disassembly/es/) | 72 | 1.114 | `COBRA_PUNTOS` (0x5FA3) |
| [Magical Tree](https://antxiko.github.io/MagicalTree-disassembly/es/) | 25 | 298 | `LEE_EL_TECLADO` (0x409C) = `lee_el_teclado` |
| [Circus Charlie](https://antxiko.github.io/CircusCharlie-disassembly/es/) | 23 | 255 | `LEE_EL_TECLADO` (0x409C) = `lee_el_teclado` |
| [Comic Bakery](https://antxiko.github.io/ComicBakery-disassembly/es/) | 20 | 206 | `LEE_EL_TECLADO` (0x409C) = `lee_el_teclado` |
| [Konami’s Mahjong Dojo](https://antxiko.github.io/KonamisMahjongDojo-disassembly/es/) | 18 | 214 | `RELLENA_VRAM` (0x4522) = `rellena_la_vram` |
| [Hyper Sports 1](https://antxiko.github.io/HyperSports1-disassembly/es/) | 17 | 210 | `LEE_EL_TECLADO` (0x409C) = `LEE_TECLADO` |
| [Yie Ar Kung-Fu](https://antxiko.github.io/YieArKungFu-disassembly/es/) | 12 | 155 | `LEE_EL_TECLADO` (0x409C) = `lee_el_teclado` |
| [Monkey Academy](https://antxiko.github.io/MonkeyAcademy-disassembly/es/) | 10 | 115 | `PINTA_BCD` (0x4718) = `PINTA_BYTES_BCD` |
| [Super Cobra](https://antxiko.github.io/SuperCobra-disassembly/es/) | 10 | 97 | `SONIDO_SIGUIENTE_VUELTA` (0x7A5D) = `SONIDO_ENCADENADO` |
| [Konami’s Billiards](https://antxiko.github.io/KonamisBilliards-disassembly/es/) | 8 | 97 | `PINTA_FASE` (0x4710) = `pinta_el_numero_de_fase` |

La matriz entera, los 58 cartuchos entre sí, está en
[Las rutinas](https://antxiko.github.io/MSX-disassembly-database/es/LAS-RUTINAS.html) de la base de datos de la
serie, con el método y el programa que la mide.
