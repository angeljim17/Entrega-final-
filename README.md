# Actividad final — Comparación semántica de textos

Equipo JMA. Herramienta para medir la similitud entre poemas, canciones tradicionales, recetas y notas breves.

La colección no usa letras comerciales. Los poemas son de dominio público, las canciones son tradicionales y las recetas y notas se redactaron para esta evidencia.

## Qué hace

1. Muestra los títulos y el texto elegido.
2. Con un texto de referencia, lista los *n* textos más similares de la colección.
3. Con un segundo texto, parte ambos en frases y dibuja la matriz de similitud. Al elegir una celda se leen las dos frases.
4. Muestra la matriz de todos los textos y permite escoger cualquier par.

El vector de cada texto sale de `sentence-transformers/paraphrase-multilingual-MiniLM-L12-v2` (Hugging Face). La similitud es el coseno.

## Requisitos

Python 3.10 o posterior.

```powershell
py -3 -m pip install -r requirements.txt
```

La primera ejecución descarga el modelo.

## Interfaz

Desde esta carpeta:

```powershell
py -3 -m streamlit run app.py
```

## Reporte con la corrida

```powershell
py -3 scripts\generar_reporte.py
```

Escribe `docs/REPORTE_comparacion_textos.pdf` y las figuras en `docs/figuras/`.

## Pruebas de la segmentación

```powershell
py -3 -m unittest tests.test_similitud
```

## Estructura

```text
app.py                  interfaz
src/corpus.py           carga y corte en frases
src/embeddings.py       modelo y caché
src/similarity.py       coseno y vecinos
corpus/coleccion.py     textos
scripts/generar_reporte.py
docs/                   PDF y figuras
```

## Video de la demostración

La evidencia pide un video del uso. Un recorrido que cubre la rúbrica, de unos tres minutos:

1. Abrir la colección y leer la Rima LIII.
2. Fijarla como texto 1 y mostrar los cinco vecinos.
3. Elegir el vecino más alto como texto 2 y abrir el mapa frase a frase.
4. Seleccionar una celda alta y leer las dos frases.
5. Abrir la matriz global, elegir una receta contra un poema y señalar el coseno bajo.

El póster del semestre está en Canva: https://canva.link/e4ru3560ixkx2kq

El PDF de esa lámina está en `docs/POSTER_Equipo_JMA.pdf`. En Canva la primera página quedó en blanco; el póster es la segunda. El PDF exportado trae solo la lámina.
