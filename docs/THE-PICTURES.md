# What the cartridge draws

Under each caption is where it comes from. They are all rebuilt by <code>make imagenes</code>, no emulator needed.

![DRAWN from 0x4894 — the title logo, which is made of tiles: the cartridge unpacks them into the pattern table and then places them column by column. The two that make the tail of the «g» sit on a third row that has artwork in two columns only](imagenes/titulo.png)

*DRAWN from 0x4894 — the title logo, which is made of tiles: the cartridge unpacks them into the pattern table and then places them column by column. The two that make the tail of the «g» sit on a third row that has artwork in two columns only*

![DRAWN by replaying the copies in CARGA_PATRONES_Y_COLORES (0x6CA2): the three thirds of the pattern table with their colour. The flowers, the grass, the brickwork and the cabbages with faces all come from there](imagenes/tiles.png)

*DRAWN by replaying the copies in CARGA_PATRONES_Y_COLORES (0x6CA2): the three thirds of the pattern table with their colour. The flowers, the grass, the brickwork and the cabbages with faces all come from there*

![DRAWN from the six streams in the table at 0x55F5 and two more: the 64 16×16 sprite patterns. The colour is not here — each sprite's own record carries it — so they come out white](imagenes/sprites.png)

*DRAWN from the six streams in the table at 0x55F5 and two more: the 64 16×16 sprite patterns. The colour is not here — each sprite's own record carries it — so they come out white*

![DRAWN from 0x4A37 — the 48 eight-byte glyphs. The tile code IS the ASCII, so they run from 0x30 («0») to 0x5F, and after the Z come the menu's «with» and the two cursor arrows](imagenes/fuente.png)

*DRAWN from 0x4A37 — the 48 eight-byte glyphs. The tile code IS the ASCII, so they run from 0x30 («0») to 0x5F, and after the Z come the menu's «with» and the two cursor arrows*

![A CAPTURE from openMSX: the first screen, with the BABYLAND PARK sign, the babies growing in cabbages and the kid's name at the bottom left](imagenes/partida.png)

*A CAPTURE from openMSX: the first screen, with the BABYLAND PARK sign, the babies growing in cabbages and the kid's name at the bottom left*

![A CAPTURE: the first of the two set-up screens, where you choose the kid. The four keys it names are the ones 0x79BA reads](imagenes/muneco.png)

*A CAPTURE: the first of the two set-up screens, where you choose the kid. The four keys it names are the ones 0x79BA reads*

![A CAPTURE: the second one, with the factory name. The ten letters live at 0xE05D and cycle round](imagenes/nombre.png)

*A CAPTURE: the second one, with the factory name. The ten letters live at 0xE05D and cycle round*
