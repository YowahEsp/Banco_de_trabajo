# Banco de trabajo

Generador de fichas para el banco de trabajo del aula (Educación de Personas Adultas). Se elige cuántas fichas se quieren de cada tipo y salen los PDF listos para imprimir, con su solucionario.

**Web:** https://yowahesp.github.io/Banco_de_trabajo/ (con contraseña)

> **Acceso con contraseña.** El programa del generador y sus listas de palabras se publican cifrados en `datos/banco.cifrado` (AES-GCM de 256 bits; clave sacada de la contraseña con PBKDF2-SHA-256 y 600 000 vueltas, como en SUPER MATH CODE). La contraseña no está en ningún archivo: sin ella la página no puede generar fichas. Los archivos de `js/` (salvo `vendor/`), `datos/*.json`, `herramientas/temas_sopas.py` y `herramientas/lista_crucigramas.py` solo existen en tu ordenador después de descifrarlos (ver «Mantenimiento»).

| Tipo | Qué lleva cada hoja | Código |
|---|---|---|
| Sumas | 25 sumas de 2 o 3 filas, de 4 cifras | `4821-B` |
| Restas | 25 restas de 4 cifras | `0573-R` |
| Sumas y restas | 15 restas y 10 sumas mezcladas | `9902-M` |
| Multiplicaciones | 20 multiplicaciones de 5 cifras por 1 cifra (de 2 a 9) | `5172-F` |
| Divisiones | 12 divisiones de 5 cifras entre 1 cifra (de 2 a 9) | `7077-D` |
| Sopa de letras | Normal: 16 palabras, 15 × 15. Ampliada: 24 palabras, 18 × 18 | `3310-S` |
| Crucigrama | 18 dibujos para escribir su nombre (A4 apaisado). Dibujos: ARASAAC o variados | `cr-7247` |

- **Cada ficha es un folio a doble cara**: dos hojas distintas del mismo tipo, cada una con su código.
- **Los códigos son al azar** y no se repiten dentro de un lote; el navegador recuerda los últimos usados para no repetirlos entre lotes.
- **Todo sale nuevo cada vez**: operaciones, cuadrículas de las sopas y crucigramas.
- **Las sopas no se repiten, aunque se usen ordenadores distintos**: 80 temas con 40 palabras o más cada uno. Qué sopas salen lo decide la hora: cada minuto tiene sus propias sopas, distintas de las de cualquier otro minuto, y cada navegador recuerda además las que ya ha usado para no repetirlas si se piden varios lotes seguidos. Un tema nunca sale dos veces seguidas, nunca repite el mismo juego de palabras (cada tema tiene miles de millones de combinaciones: harían falta miles de años para agotarlas) y dos palabras que se contienen (PIE y PIERNA) nunca van juntas. Solo podrían coincidir dos ordenadores usados con pocos minutos de diferencia, si uno de ellos tiene mal la hora.
- Se descargan hasta tres PDF: fichas (vertical), crucigramas (apaisado; al imprimir a doble cara, voltear por el borde corto) y solucionario.
- **Opción «2 páginas por hoja»** (casilla junto a «Solucionario»; el navegador la recuerda): además de los PDF de siempre, que no cambian, sale otra versión de cada uno con dos páginas en cada cara del papel, para gastar la mitad. Hace lo mismo que el script `pdf2` / «Combinar PDF 2 por hoja» (versión 2.4):
  - Se quita el blanco sobrante y el contenido se amplía hasta el margen de impresión (5 mm), con 1,5 mm de hueco a cada lado de la línea central. Las páginas del mismo tipo comparten recorte, para que la letra salga igual en todas.
  - La cuadrícula de fondo de las operaciones no cuenta como contenido: se ve detrás, recortada al borde.
  - Fichas y solucionario: hoja apaisada, dos páginas una al lado de otra (cada cara del papel lleva las dos hojas de una ficha). Crucigramas: como son apaisados, la hoja pasa a vertical, con un crucigrama encima de otro.
  - La caja de contenido no se adivina analizando el PDF: se mide mientras se dibuja. Comprobado que medir no cambia el dibujo (PDF idénticos byte a byte con y sin medición).
- Los PDF se crean en el propio navegador; no se envía nada a ningún servidor.

## De dónde sale cada tipo

Nada está hecho desde cero: cada tipo copia el trabajo ya aprobado. Este repositorio es **independiente** y no cambia ninguno de los otros.

- **Operaciones**: la «hoja amplia» de [Generador_operaciones](https://github.com/yowahesp/Generador_operaciones) (versión `1f7fd27`), que reproduce los cuadernillos. Aquí se dibuja directamente en PDF vectorial (con [pdf-lib](https://pdf-lib.js.org)), así que imprimir y descargar dan lo mismo. Comparada píxel a píxel con los cuadernillos originales. Las multiplicaciones por una cifra usan las medidas de la hoja amplia «×1 cifra» del generador (4 columnas, letra F) y su solucionario con las llevadas en rojo; comparadas con la hoja modelo, coinciden salvo desplazamientos de medio punto debidos a la impresión desde el navegador. Las divisiones entre una cifra usan la hoja amplia «÷1 cifra» (3 columnas × 4 filas, letra D): dividendo y «galera» con el divisor; en el solucionario, el cociente en verde y, debajo del dividendo, cada resto con la cifra que se baja (sin escribir la resta). Comparadas con la hoja modelo (una captura de pantalla), coinciden una a una.
- **Sopas de letras**: las reglas y la maqueta del cuaderno «Sopas de letras: 50 fichas de vocabulario cotidiano» (octubre de 2026): el mismo número de palabras en cada dirección (→ ↓ ↘ ↗; cuatro en la normal, seis en la ampliada), ninguna al revés, cada palabra aparece una sola vez y el relleno no forma palabras malsonantes. Las cuadrículas son nuevas cada vez.
  - Los 50 temas del cuaderno se han ampliado a 40 palabras o más y se han añadido 31 temas nuevos (80 en total; «Los meses» y «Los días de la semana» se juntan en «El calendario»).
  - Dos palabras que se contienen (PIE y PIERNA, METRO y KILÓMETRO) nunca van en la misma sopa: se agrupan y de cada grupo sale como mucho una.
  - La ampliada usa casillas de 8,5 mm y letra de 14,8 pt; en el solucionario, todas las cuadrículas miden 81 mm.
- **Crucigramas**: el generador de cruzadas con pictogramas del proyecto de [fichas de alfabetización](https://github.com/yowahesp/fichas-alfabetizacion) (`herramientas/crucigramas`), traducido a JavaScript para que funcione en el navegador, con las mismas reglas del formato aprobado (cr-01…cr-25):
  - 18 palabras; ninguna pareja que se confunda en el mismo crucigrama.
  - Cruces solo en letra idéntica y sin tilde; números fuera de la rejilla; ningún hueco cerrado.
  - Casillas lo más grandes posible (en las pruebas, entre 13,5 y 15,5 mm; media de 14,2 mm).
  - Dibujos de 24 a 32 mm junto a su palabra, con 2 mm de aire.
  - Solución en letra ligada.
  - La lista cerrada pasa de 149 a **600 palabras**, cada una con su pictograma revisado a la vista. Las palabras van rotando: primero salen las menos usadas.
  - **Tres estilos de dibujo** (proyecto «Repertorio de dibujos»). En la tarjeta del crucigrama se elige *ARASAAC* (siempre ARASAAC, como hasta ahora; es lo que sale si no se toca nada) o *Variados*: cada crucigrama lleva un solo estilo, y en un lote salen por turnos ARASAAC, [Mulberry Symbols](https://mulberrysymbols.org) y dibujos propios. Un crucigrama de un estilo solo usa palabras que tienen dibujo en ese estilo (ARASAAC 600, Mulberry 363, propios 169), así que nunca se mezclan estilos en una hoja; el icono del enunciado y la atribución del pie también son los de su estilo. Los dibujos de Mulberry y los propios se revisaron uno a uno a 28 mm, en color y en grises, frente al de ARASAAC.

## Cambios respecto a los originales

- La solución de los crucigramas usa la letra ligada **Abecedario** (GPL), porque MemimaM no se puede publicar.
- La lista de 600 palabras no sigue la progresión de Palau: son palabras cotidianas sin restricción de lección, como en el repertorio cr-01…cr-25.

## Archivos

```
index.html                  página del generador y candado
datos/banco.cifrado         programa y listas, cifrados (lo que se publica)
js/comun.js                 azar, códigos, utilidades de dibujo
js/operaciones.js           sumas, restas y mixta (hoja amplia)
js/sopas.js                 sopas de letras: generación, comprobación y dibujo
js/crucigramas-motor.js     motor de los crucigramas (también como Web Worker)
js/crucigramas.js           reparto de palabras, trabajo en paralelo y dibujo
js/documento.js             montaje de los PDF de un lote
js/dos-por-hoja.js          opción «2 páginas por hoja» (mide el contenido y monta las hojas)
js/banco.js                 interfaz
js/vendor/                  pdf-lib 1.17.1 y @pdf-lib/fontkit 1.1.1 (MIT)
datos/sopas.json            80 temas de 40 palabras o más y su secuencia (herramientas/construir_sopas.py)
datos/crucigramas.json      600 palabras, proporción de cada dibujo y parejas que se confunden
pictos/                     600 pictogramas de ARASAAC en blanco y negro
pictos_mulberry/            363 dibujos de Mulberry Symbols (PNG desde los SVG oficiales)
pictos_propios/             169 dibujos propios (PNG desde los SVG del repertorio)
fuentes/                    Liberation Sans Bold (OFL) y Abecedario (GPL 2)
herramientas/               lista de palabras, preparación de pictogramas y comprobaciones
```

## Mantenimiento

**Abrir y cerrar el candado** (necesita Node 18 o más)

Antes de tocar nada, descifra los archivos; al acabar, vuelve a cifrarlos y sube solo `datos/banco.cifrado`:

```bash
node herramientas/candado.js abrir     # pide la contraseña y deja js/, datos/… en su sitio
# … cambios, comprobaciones …
node herramientas/candado.js cerrar    # pide la contraseña (dos veces) y crea datos/banco.cifrado
git add datos/banco.cifrado && git commit -m "…" && git push
```

Los archivos descifrados están en `.gitignore`, así que no se suben por descuido. Para **cambiar la contraseña**: `abrir` con la antigua y `cerrar` con la nueva.

**Cambiar o añadir palabras de los crucigramas**

1. Edita `herramientas/lista_crucigramas.py`. Antes, revisa el pictograma en blanco y negro: sin texto, sin flechas y que no se confunda con otra palabra.
2. Prepara los pictogramas y el archivo de datos:
   ```bash
   cd herramientas
   python3 preparar_pictos.py
   ```
   Necesita Python 3 con `numpy` y `Pillow`, y `curl`.

**Dibujos de Mulberry y propios de los crucigramas**

Los PNG de `pictos_mulberry/` y `pictos_propios/` se llaman igual que los de `pictos/` y salen del proyecto «Repertorio de dibujos» (catálogo castellano → archivo y SVG). Después de añadir o cambiar alguno, o de ejecutar `preparar_pictos.py`, apunta en los datos qué palabras tienen dibujo en cada estilo:

```bash
cd herramientas
python3 estilos_crucigramas.py
```

**Cambiar o añadir temas y palabras de las sopas**

1. Edita `herramientas/temas_sopas.py`: cada tema necesita 40 palabras o más, de 3 a 14 letras, escritas con sus tildes.
2. Comprueba y crea el archivo de datos:
   ```bash
   cd herramientas
   python3 construir_sopas.py        # necesita pyspellchecker y Node
   node comprobar_secuencia.js       # comprueba la secuencia (tarda unos 4 minutos)
   ```
   `construir_sopas.py` no escribe nada si hay errores o palabras que no están en el diccionario: las correctas se añaden a `ACEPTADAS`. Cambiar las palabras de un tema cambia también qué juegos de palabras salen de ese tema (y podrían volver a salir juegos ya usados con la lista anterior).

**Comprobar un lote descargado**

Necesita `pdfplumber` y `pymupdf`.

```bash
python3 herramientas/verificar_lote.py Banco_fichas.pdf Banco_crucigramas.pdf Banco_solucionario.pdf
python3 herramientas/verificar_dibujos.py Banco_crucigramas.pdf Banco_solucionario.pdf
```

Lo que comprueban:
- **Operaciones** (también multiplicaciones y divisiones): la aritmética, las llevadas, el cociente y cada resto, y que el enunciado coincida con el solucionario.
- **Sopas** (los dos tamaños): que cada palabra salga una sola vez, las mismas por dirección, que no haya malsonantes, que no se repita ninguna sopa en el lote, que no se salga nada del margen y que la solución coincida.
- **Crucigramas**: que ficha y solución sean iguales, que haya 18 palabras, que cada dibujo lleve el número de su palabra y que cada crucigrama use un solo estilo de dibujo.

## Licencias de terceros

- **Pictogramas**: Sergio Palao. Origen: ARASAAC (https://arasaac.org). Licencia: CC BY-NC-SA. Propiedad: Gobierno de Aragón.
- **Pictogramas de Mulberry** (`pictos_mulberry/`): Mulberry Symbols (https://mulberrysymbols.org), © Steve Lee. Licencia: CC BY-SA 4.0. Los PNG son una conversión de los SVG oficiales y se publican con la misma licencia.
- **Dibujos propios** (`pictos_propios/`): Yowah. Licencia: CC BY-SA 4.0.
- **Liberation Sans**: SIL Open Font License 1.1 (`fuentes/OFL-LiberationSans.txt`).
- **Abecedario**: JJMG, GNU GPL 2 (`fuentes/GPL-2.txt`).
- **pdf-lib y fontkit**: MIT (`js/vendor/`).
