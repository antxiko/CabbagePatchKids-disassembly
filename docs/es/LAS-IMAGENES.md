# Lo que el cartucho dibuja

Debajo de cada pie está de dónde sale. Se rehacen con <code>make imagenes</code> y no hace falta emulador.

![DIBUJADO desde 0x4894 — el logotipo del título, que son tiles: el cartucho los descomprime en la tabla de patrones y luego los coloca columna a columna. Los dos de la cola de la «g» van en una tercera fila que sólo tiene dibujo en dos columnas](../imagenes/titulo.png)

*DIBUJADO desde 0x4894 — el logotipo del título, que son tiles: el cartucho los descomprime en la tabla de patrones y luego los coloca columna a columna. Los dos de la cola de la «g» van en una tercera fila que sólo tiene dibujo en dos columnas*

![DIBUJADOS repitiendo las copias de CARGA_PATRONES_Y_COLORES (0x6CA2): los tres tercios de la tabla de patrones con su color. Las flores, la hierba, el ladrillo y los repollos con cara salen de ahí](../imagenes/tiles.png)

*DIBUJADOS repitiendo las copias de CARGA_PATRONES_Y_COLORES (0x6CA2): los tres tercios de la tabla de patrones con su color. Las flores, la hierba, el ladrillo y los repollos con cara salen de ahí*

![DIBUJADOS de los seis flujos de la tabla de 0x55F5 y dos más: los 64 patrones de sprite de 16x16. El color no está aquí —lo pone la ficha de cada sprite—, así que salen en blanco](../imagenes/sprites.png)

*DIBUJADOS de los seis flujos de la tabla de 0x55F5 y dos más: los 64 patrones de sprite de 16x16. El color no está aquí —lo pone la ficha de cada sprite—, así que salen en blanco*

![DIBUJADA de 0x4A37 — los 48 glifos de ocho bytes. El código de tile ES el ASCII, así que van del 0x30 («0») al 0x5F, y detrás de la Z quedan el «with» del menú y las dos flechas del cursor](../imagenes/fuente.png)

*DIBUJADA de 0x4A37 — los 48 glifos de ocho bytes. El código de tile ES el ASCII, así que van del 0x30 («0») al 0x5F, y detrás de la Z quedan el «with» del menú y las dos flechas del cursor*

![CAPTURA de openMSX: la primera pantalla, con el cartel de BABYLAND PARK, los bebés creciendo en repollos y el nombre del muñeco abajo a la izquierda](../imagenes/partida.png)

*CAPTURA de openMSX: la primera pantalla, con el cartel de BABYLAND PARK, los bebés creciendo en repollos y el nombre del muñeco abajo a la izquierda*

![CAPTURA: la primera de las dos pantallas de preparación, la de elegir el muñeco. Las cuatro teclas que dice son las que lee 0x79BA](../imagenes/muneco.png)

*CAPTURA: la primera de las dos pantallas de preparación, la de elegir el muñeco. Las cuatro teclas que dice son las que lee 0x79BA*

![CAPTURA: la segunda, con el nombre de fábrica. Las diez letras viven en 0xE05D y se recorren en redondo](../imagenes/nombre.png)

*CAPTURA: la segunda, con el nombre de fábrica. Las diez letras viven en 0xE05D y se recorren en redondo*
