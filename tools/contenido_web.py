#!/usr/bin/env python3
"""EL CONTENIDO de la web de este juego: lo unico que es de este juego.

jekyll.py y make_web.py son la maquinaria y no llevan dentro el nombre de
ningun juego: lo leen de aqui.
"""

NOMBRE = 'Cabbage Patch Kids'
EDITOR = 'Konami'
ANIO = 1984
REPOSITORIO = 'https://github.com/antxiko/CabbagePatchKids-disassembly'

CODIGO = 7981
COMENTARIOS = 974
DATOS = 8403
DENSIDAD_EN = '24.5%'
DENSIDAD_ES = '24,5 %'
ESTILO = '\n:root{--tinta:#cfd0d4;--suave:#83868f;--fondo:#000;--panel:#0c0e13;--linea:#23262e;\n  --rojo:#ff897d;--cyan:#65dbef;--verde:#3eb849;--oro:#ded087}\n@media (prefers-color-scheme:light){:root{--tinta:#191a1e;--suave:#5a5d66;--fondo:#e9e7e1;\n  --panel:#f7f6f2;--linea:#d0cdc5;--rojo:#b23f34;--cyan:#1c6b7c;--verde:#2b7734;--oro:#8a7420}}\n:root[data-theme="dark"]{--tinta:#cfd0d4;--suave:#83868f;--fondo:#000;--panel:#0c0e13;\n  --linea:#23262e;--rojo:#ff897d;--cyan:#65dbef;--verde:#3eb849;--oro:#ded087}\n:root[data-theme="light"]{--tinta:#191a1e;--suave:#5a5d66;--fondo:#e9e7e1;--panel:#f7f6f2;\n  --linea:#d0cdc5;--rojo:#b23f34;--cyan:#1c6b7c;--verde:#2b7734;--oro:#8a7420}\n*{box-sizing:border-box}\nbody{margin:0;background:var(--fondo);color:var(--tinta);padding:0 1.25rem 6rem;\n  font:15px/1.7 ui-monospace,"SF Mono",Menlo,Consolas,monospace}\n.w{max-width:1120px;margin:0 auto}\n.n{max-width:68ch}\nh1,h2,h3,h4{font-weight:400;text-wrap:balance}\na{color:var(--cyan)}\nimg{image-rendering:pixelated;max-width:100%;height:auto;display:block}\nheader.top{display:flex;flex-direction:column;align-items:center;gap:1.5rem;\n  padding:4rem 0 2rem;text-align:center}\nheader.top img{width:min(100%,642px)}\n.claim{max-width:60ch;color:var(--suave);font-size:1.05rem}\n.claim b{color:var(--tinta);font-weight:400}\n.ficha{display:flex;flex-wrap:wrap;justify-content:center;gap:0 1.5rem;width:100%;\n  font-size:12px;letter-spacing:.08em;text-transform:uppercase;color:var(--suave);\n  border-top:1px solid var(--linea);border-bottom:1px solid var(--linea);padding:.85rem 0}\n.ficha b{color:var(--rojo);font-weight:400}\nnav{display:flex;flex-wrap:wrap;gap:1.25rem;justify-content:center;padding:1.25rem 0;\n  font-size:12px;letter-spacing:.08em;text-transform:uppercase}\nnav a{color:var(--suave);text-decoration:none;border-bottom:1px solid transparent}\nnav a:hover,nav a:focus{color:var(--tinta);border-bottom-color:var(--rojo)}\nnav.docs{border-top:1px solid var(--linea);border-bottom:1px solid var(--linea);\n  margin-bottom:1rem}\nsection{margin-top:4.5rem;scroll-margin-top:1rem}\nsection>h2{font-size:1rem;letter-spacing:.1em;text-transform:uppercase;\n  border-left:3px solid var(--rojo);padding-left:.9rem;margin:0 0 1.5rem}\n.cifras{display:grid;gap:1px;background:var(--linea);border:1px solid var(--linea);\n  grid-template-columns:repeat(auto-fit,minmax(160px,1fr))}\n.cifra{background:var(--panel);padding:1.1rem}\n.cifra b{display:block;font-size:1.7rem;color:var(--oro);font-weight:400;\n  font-variant-numeric:tabular-nums;line-height:1.2}\n.cifra span{font-size:11px;letter-spacing:.07em;text-transform:uppercase;color:var(--suave)}\n.hall{border-top:1px solid var(--linea);padding-top:1.75rem;margin-top:2.5rem}\n.hall:first-of-type{border-top:0;padding-top:0;margin-top:0}\n.hall h3{margin:0 0 .75rem;font-size:1.15rem;color:var(--rojo)}\n.hall h4{color:var(--oro);margin:1.5rem 0 .5rem;font-size:.95rem}\n.hall p{margin:0 0 1rem}\npre.asm{background:var(--panel);border-left:2px solid var(--verde);margin:1.25rem 0;\n  padding:1rem 1.1rem;overflow-x:auto;font-size:13px;line-height:1.6;color:var(--tinta)}\n.par{display:grid;gap:1.25rem;grid-template-columns:1fr}\n@media(min-width:820px){.par{grid-template-columns:1fr 1fr}}\n.par figure{margin:0}\ntable{border-collapse:collapse;width:100%;margin:1.25rem 0;font-size:13px;display:block;\n  overflow-x:auto}\nth,td{text-align:left;padding:.5rem .75rem;border-bottom:1px solid var(--linea)}\nth{color:var(--suave);font-weight:400;font-size:11px;letter-spacing:.07em;text-transform:uppercase}\ntd.num{font-variant-numeric:tabular-nums;color:var(--oro)}\n.nivel{margin-top:2rem}\n.nivel h3{margin:0 0 .9rem;font-size:.95rem;letter-spacing:.06em;text-transform:uppercase}\n.nivel em{color:var(--cyan);font-style:normal}\n.sep{color:var(--suave);margin:0 .6rem}\n.rejilla{display:grid;gap:.9rem;grid-template-columns:repeat(auto-fill,minmax(250px,1fr))}\n.rejilla figure{margin:0;background:var(--panel);box-shadow:0 0 0 1px var(--linea)}\n.rejilla figcaption{display:flex;justify-content:space-between;padding:.45rem .65rem;\n  font-size:11px;color:var(--suave);border-top:1px solid var(--linea)}\n.dir{font-variant-numeric:tabular-nums;color:var(--verde)}\nfooter{margin-top:5rem;padding-top:1.5rem;border-top:1px solid var(--linea);\n  color:var(--suave);font-size:12px}\n\n/* Aviso de trabajo en curso: tiene que verse antes que las cifras, porque un\n   100% mal leido hace mas dano que no ponerlo. */\n.aviso{background:#3a2a10;border-left:3px solid var(--oro);margin:1.5rem auto;\n  padding:1rem 1.2rem;max-width:900px;border-radius:4px}\n.aviso p{margin:0;color:var(--tinta);font-size:15px;line-height:1.65}\n.galeria{display:grid;grid-template-columns:repeat(auto-fit,minmax(280px,1fr));\n  gap:1.5rem;margin:1.5rem 0}\n.galeria figure{margin:0}\n.galeria img{width:100%;height:auto;image-rendering:pixelated;\n  border:1px solid var(--linea);border-radius:3px}\n.galeria figcaption{color:var(--suave);font-size:13px;margin-top:.5rem}\naudio{display:block;width:100%;max-width:640px;margin:.75rem 0 1.5rem}\n'
RUTINAS = 288

PIE_LEGAL = {'es': '<em>Cabbage Patch Kids</em> lo publico Konami para MSX; su numero de catalogo es RC-716 y son 16 KB. Todos los derechos sobre el juego siguen siendo de sus titulares. Este trabajo es de preservacion, estudio y documentacion, y la imagen del cartucho no se distribuye.', 'en': '<em>Cabbage Patch Kids</em> was published by Konami for the MSX; its catalogue number is RC-716 and it is 16 KB. All rights in the game remain with their holders. This is preservation, study and documentation work, and the cartridge image is not distributed.'}

PORTADA = {
    'es': dict(
        titulo='Cabbage Patch Kids — desensamblado comentado',
        claim='Antes de jugar, el cartucho te hace dos preguntas: <b>qué muñeco quieres</b> y <b>cómo se llama</b>. El nombre, diez letras que de fábrica dicen ANNA LEE, te acompaña abajo en la pantalla toda la partida. Y el parque por el que anda se llama BABYLAND, con los bebés creciendo en repollos.',
        ficha=['Konami · <b>© Konami 1984</b>', 'Cartucho <b>RC-716</b>, 16 KB', 'MSX1 · <b>página 1</b>', 'Volcado <b>114945c7…</b>'],
        h_num='El cartucho en cifras',
        cifras=[('100 %', 'del binario explicado'), ('288', 'rutinas identificadas'), ('7.981', 'bytes de código'), ('8.403', 'bytes de datos'), ('0', 'bytes sin identificar'), ('24,5 %', 'de densidad de comentarios')],
        pie_leg='Esto es trabajo de documentación y preservación: el código y los gráficos siguen siendo de sus autores y de Konami, y la imagen del cartucho no se distribuye.',
        aviso='<b>La galería no lleva capturas.</b> Los gráficos están <b>dibujados desde los bytes de la ROM</b>: <code>tools/graficos.py</code> rehace la memoria de vídeo con las mismas copias que hace el cartucho y descomprime sus rachas con el mismo formato que corre el Z80. Las tres capturas de emulador que hay lo dicen en su pie. El listado y las cifras salen del binario y se reproducen con <code>make</code>.',
    ),
    'en': dict(
        titulo='Cabbage Patch Kids — a commented disassembly',
        claim='Before you play, the cartridge asks you two things: <b>which kid you want</b> and <b>what it is called</b>. The name, ten letters that come out of the factory saying ANNA LEE, stays at the bottom of the screen for the whole game. And the park it walks through is called BABYLAND, with the babies growing in cabbages.',
        ficha=['Konami · <b>© Konami 1984</b>', 'An <b>RC-716</b> 16 KB cartridge', 'MSX1 · <b>page 1</b>', 'Dump <b>114945c7…</b>'],
        h_num='The cartridge in numbers',
        cifras=[('100%', 'of the binary explained'), ('288', 'routines identified'), ('7,981', 'bytes of code'), ('8,403', 'bytes of data'), ('0', 'bytes unidentified'), ('24.5%', 'comment density')],
        pie_leg='This is documentation and preservation work: the code and artwork still belong to their authors and to Konami, and the cartridge image is not distributed.',
        aviso="<b>The gallery has no screenshots.</b> The graphics are <b>drawn from the ROM's bytes</b>: <code>tools/graficos.py</code> rebuilds video memory with the same copies the cartridge makes and decompresses its runs with the same format the Z80 runs. The three emulator captures there are say so in their caption. The listing and the numbers come from the binary and are reproduced with <code>make</code>.",
    ),
}

PAGINAS = [
    [('THE-GAME.html', 'EL-JUEGO.html', 'The game', 'El juego',
      'what the game is and how it plays',
      'qu&eacute; es el juego y c&oacute;mo se juega'),
     ('THE-PICTURES.html', 'LAS-IMAGENES.html', 'What the cartridge draws', 'Lo que el cartucho dibuja',
      'every picture drawn from the ROM, with its caption',
      'todas las im&aacute;genes dibujadas desde la ROM, con su pie'),
     ('THE-MUSIC.html', 'LA-MUSICA.html', 'The music', 'La m&#250;sica',
      'the tunes, from its own sound engine',
      'las m&uacute;sicas, de su propio motor de sonido')],
    [('CURIOSITIES.html', 'CURIOSIDADES.html', 'Curiosities', 'Curiosidades',
      'what turned up when taking it apart, and what is still open',
      'lo que apareci&oacute; al desmontarlo y lo que queda abierto')],
    [('UNDER-THE-HOOD.html', 'POR-DENTRO.html', 'Under the hood', 'Por dentro',
      'getting started, the cartridge, the code and the emulator',
      'empezar, el cartucho, el c&oacute;digo y el emulador')],
]

VIEJAS = {
    'FINDINGS.html': 'CURIOSITIES.html',
    'HALLAZGOS.html': 'CURIOSIDADES.html',
    'GETTING-STARTED.html': 'UNDER-THE-HOOD.html',
    'EMPEZAR.html': 'POR-DENTRO.html',
    'IN-THE-EMULATOR.html': 'UNDER-THE-HOOD.html',
    'EN-EL-EMULADOR.html': 'POR-DENTRO.html',
    'OPEN-QUESTIONS.html': 'CURIOSITIES.html',
    'PREGUNTAS-ABIERTAS.html': 'CURIOSIDADES.html',
    'THE-CARTRIDGE.html': 'UNDER-THE-HOOD.html',
    'EL-CARTUCHO.html': 'POR-DENTRO.html',
    'THE-CODE.html': 'UNDER-THE-HOOD.html',
    'EL-CODIGO.html': 'POR-DENTRO.html',
}

LOGOTIPO = 'titulo.png'

# Los pies de las imagenes de la galeria: (imagen, pie en castellano, pie en ingles)
GALERIA = [('titulo.png',
  'DIBUJADO desde 0x4894 — el logotipo del título, que son tiles: el cartucho los descomprime en '
  'la tabla de patrones y luego los coloca columna a columna. Los dos de la cola de la «g» van en '
  'una tercera fila que sólo tiene dibujo en dos columnas',
  'DRAWN from 0x4894 — the title logo, which is made of tiles: the cartridge unpacks them into the '
  'pattern table and then places them column by column. The two that make the tail of the «g» sit '
  'on a third row that has artwork in two columns only'),
 ('tiles.png',
  'DIBUJADOS repitiendo las copias de CARGA_PATRONES_Y_COLORES (0x6CA2): los tres tercios de la '
  'tabla de patrones con su color. Las flores, la hierba, el ladrillo y los repollos con cara '
  'salen de ahí',
  'DRAWN by replaying the copies in CARGA_PATRONES_Y_COLORES (0x6CA2): the three thirds of the '
  'pattern table with their colour. The flowers, the grass, the brickwork and the cabbages with '
  'faces all come from there'),
 ('sprites.png',
  'DIBUJADOS de los seis flujos de la tabla de 0x55F5 y dos más: los 64 patrones de sprite de '
  '16x16. El color no está aquí —lo pone la ficha de cada sprite—, así que salen en blanco',
  'DRAWN from the six streams in the table at 0x55F5 and two more: the 64 16×16 sprite patterns. '
  "The colour is not here — each sprite's own record carries it — so they come out white"),
 ('fuente.png',
  'DIBUJADA de 0x4A37 — los 48 glifos de ocho bytes. El código de tile ES el ASCII, así que van '
  'del 0x30 («0») al 0x5F, y detrás de la Z quedan el «with» del menú y las dos flechas del cursor',
  'DRAWN from 0x4A37 — the 48 eight-byte glyphs. The tile code IS the ASCII, so they run from 0x30 '
  "(«0») to 0x5F, and after the Z come the menu's «with» and the two cursor arrows"),
 ('partida.png',
  'CAPTURA de openMSX: la primera pantalla, con el cartel de BABYLAND PARK, los bebés creciendo en '
  'repollos y el nombre del muñeco abajo a la izquierda',
  'A CAPTURE from openMSX: the first screen, with the BABYLAND PARK sign, the babies growing in '
  "cabbages and the kid's name at the bottom left"),
 ('muneco.png',
  'CAPTURA: la primera de las dos pantallas de preparación, la de elegir el muñeco. Las cuatro '
  'teclas que dice son las que lee 0x79BA',
  'A CAPTURE: the first of the two set-up screens, where you choose the kid. The four keys it '
  'names are the ones 0x79BA reads'),
 ('nombre.png',
  'CAPTURA: la segunda, con el nombre de fábrica. Las diez letras viven en 0xE05D y se recorren en '
  'redondo',
  'A CAPTURE: the second one, with the factory name. The ten letters live at 0xE05D and cycle '
  'round')]
