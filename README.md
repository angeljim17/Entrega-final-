# Actividad final — Comparación semántica de textos

Herramienta para medir la similitud entre poemas, canciones tradicionales, recetas y notas breves.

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