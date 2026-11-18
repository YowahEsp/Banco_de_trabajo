"""Añade a datos/crucigramas.json los otros dos estilos de dibujo de los crucigramas.

Para cada palabra que tiene dibujo en pictos_mulberry/ o en pictos_propios/ (con el mismo
nombre de archivo que en pictos/), guarda la proporción ancho/alto del PNG:
  «am» → Mulberry Symbols     «ao» → dibujos propios
Las palabras sin dibujo en un estilo no salen en los crucigramas de ese estilo.

Los PNG salen del proyecto «Repertorio de dibujos» (catálogo castellano → archivo, SVG
revisados a 28 mm). Hay que volver a ejecutar este script después de preparar_pictos.py,
porque ese vuelve a escribir datos/crucigramas.json desde cero.

    cd herramientas
    python3 estilos_crucigramas.py
"""
import json
import os

from PIL import Image

RAIZ = os.path.join(os.path.dirname(os.path.abspath(__file__)), '..')
DATOS = os.path.join(RAIZ, 'datos', 'crucigramas.json')
ESTILOS = {'am': 'pictos_mulberry', 'ao': 'pictos_propios'}

d = json.load(open(DATOS, encoding='utf-8'))
for x in d['palabras']:
    for campo, carpeta in ESTILOS.items():
        ruta = os.path.join(RAIZ, carpeta, x['f'] + '.png')
        if os.path.exists(ruta):
            ancho, alto = Image.open(ruta).size
            x[campo] = round(ancho / alto, 4)
        else:
            x.pop(campo, None)
with open(DATOS, 'w', encoding='utf-8') as f:
    json.dump(d, f, ensure_ascii=False, separators=(',', ':'))
for campo, carpeta in ESTILOS.items():
    print(f'{carpeta}: {sum(campo in x for x in d["palabras"])} palabras')
