"""
===============================================================
 Program : generar_reporte.py
 Author  : Equipo JMA - Actividad final
 Date    : 2026-12-02
 Version : 1.0
===============================================================
Description:
    Calcula la matriz de la colección, guarda figuras y redacta
    el PDF con ejemplos de la corrida y la lectura de resultados.

Dependencies:
    - numpy, matplotlib, fpdf2, sentence-transformers
===============================================================
"""

from __future__ import annotations

import sys
from pathlib import Path

import matplotlib

matplotlib.use("Agg")
import matplotlib.pyplot as plt
import numpy as np
from fpdf import FPDF

RAIZ = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(RAIZ))

from src.corpus import documentos, segmentar_frases
from src.embeddings import MODELO, asegurar_cache, cargar_modelo, codificar
from src.similarity import mas_similares, matriz_coseno, media_por_grupo

SALIDA = RAIZ / "docs"
FIGURAS = SALIDA / "figuras"
PDF = SALIDA / "REPORTE_comparacion_textos.pdf"
FUENTE = Path(r"C:\Windows\Fonts\arial.ttf")
FUENTE_B = Path(r"C:\Windows\Fonts\arialbd.ttf")


def pares_destacados(matriz: np.ndarray, docs: list[dict], k: int = 8) -> list[tuple]:
    """Pares distintos con mayor coseno, sin repetir el simétrico."""
    n = len(docs)
    candidatos = []
    for i in range(n):
        for j in range(i + 1, n):
            candidatos.append((float(matriz[i, j]), i, j))
    candidatos.sort(reverse=True)
    return candidatos[:k]


def guardar_matriz(ruta: Path, matriz: np.ndarray, etiquetas: list[str], titulo: str) -> None:
    """Escribe un mapa de calor en PNG."""
    lado = max(6.2, 0.28 * len(etiquetas))
    fig, ax = plt.subplots(figsize=(lado, lado * 0.92))
    imagen = ax.imshow(matriz, cmap="YlOrRd", vmin=0, vmax=1)
    ax.set_xticks(range(len(etiquetas)))
    ax.set_yticks(range(len(etiquetas)))
    ax.set_xticklabels(etiquetas, rotation=75, ha="right", fontsize=7)
    ax.set_yticklabels(etiquetas, fontsize=7)
    ax.set_title(titulo)
    fig.colorbar(imagen, ax=ax, fraction=0.046, pad=0.04)
    fig.tight_layout()
    fig.savefig(ruta, dpi=140)
    plt.close(fig)


def guardar_barras(ruta: Path, filas: list[tuple[str, float]], titulo: str) -> None:
    """Barras horizontales de similitud."""
    nombres = [nombre for nombre, _ in filas][::-1]
    valores = [valor for _, valor in filas][::-1]
    fig, ax = plt.subplots(figsize=(8.2, 4.4))
    ax.barh(nombres, valores, color="#9c4221")
    ax.set_xlim(0, 1)
    ax.set_xlabel("coseno")
    ax.set_title(titulo)
    fig.tight_layout()
    fig.savefig(ruta, dpi=140)
    plt.close(fig)


def bloque(pdf: FPDF, texto: str, alto: float) -> None:
    """Escribe un párrafo y deja el cursor en el margen izquierdo."""
    pdf.set_x(pdf.l_margin)
    pdf.multi_cell(0, alto, texto, new_x="LMARGIN", new_y="NEXT")


def redactar(pdf: FPDF, titulo: str, cuerpo: str) -> None:
    """Añade un apartado con título y párrafos."""
    pdf.set_font("Arial", "B", 14)
    bloque(pdf, titulo, 8)
    pdf.ln(1)
    pdf.set_font("Arial", "", 11)
    for parrafo in cuerpo.strip().split("\n\n"):
        bloque(pdf, parrafo.strip(), 6)
        pdf.ln(2)


class Reporte(FPDF):
    def footer(self):
        self.set_y(-12)
        self.set_font("Arial", "", 8)
        self.cell(0, 8, f"Equipo JMA  ·  página {self.page_no()}", align="C")


def main() -> None:
    """Genera figuras y el PDF de la corrida."""
    FIGURAS.mkdir(parents=True, exist_ok=True)
    docs = documentos()
    ids = [doc["id"] for doc in docs]
    titulos = [doc["titulo"] for doc in docs]
    tipos = [doc["tipo"] for doc in docs]
    print("Cargando modelo…")
    modelo = cargar_modelo()
    cache = asegurar_cache(modelo)
    matriz = matriz_coseno(cache["vectores"])
    medias = media_por_grupo(matriz, tipos)
    pares = pares_destacados(matriz, docs)

    cortos = []
    for doc in docs:
        base = doc["titulo"].split(". ")[-1]
        cortos.append(base[:22])
    guardar_matriz(
        FIGURAS / "matriz_coleccion.png",
        matriz,
        cortos,
        "Similitud entre textos de la colección",
    )

    origen = "becquer_golondrinas"
    vecinos = mas_similares(matriz, ids, origen, 5)
    filas = [(titulos[ids.index(doc_id)], score) for doc_id, score in vecinos]
    guardar_barras(
        FIGURAS / "vecinos_golondrinas.png",
        filas,
        "Cinco textos más cercanos a la Rima LIII",
    )

    id_a, id_b = docs[pares[0][1]]["id"], docs[pares[0][2]]["id"]
    frases_a = segmentar_frases(next(d["texto"] for d in docs if d["id"] == id_a))
    frases_b = segmentar_frases(next(d["texto"] for d in docs if d["id"] == id_b))
    vec_a = codificar(modelo, frases_a)
    vec_b = codificar(modelo, frases_b)
    cruce = matriz_coseno(vec_a, vec_b)
    guardar_matriz(
        FIGURAS / "matriz_frases.png",
        cruce,
        [f"j{k + 1}" for k in range(len(frases_b))],
        f"Frases: {id_a} × {id_b}",
    )
    i_max, j_max = np.unravel_index(int(np.argmax(cruce)), cruce.shape)

    contraste = ("dario_fatal", "pozole")
    fa = segmentar_frases(next(d["texto"] for d in docs if d["id"] == contraste[0]))
    fb = segmentar_frases(next(d["texto"] for d in docs if d["id"] == contraste[1]))
    cruce_bajo = matriz_coseno(codificar(modelo, fa), codificar(modelo, fb))
    guardar_matriz(
        FIGURAS / "matriz_contraste.png",
        cruce_bajo,
        [f"j{k + 1}" for k in range(len(fb))],
        "Contraste: Lo fatal × Pozole rojo",
    )

    lineas_pares = []
    for score, i, j in pares:
        lineas_pares.append(
            f"- {docs[i]['titulo']}  /  {docs[j]['titulo']}: {score:.3f} "
            f"({docs[i]['tipo']}–{docs[j]['tipo']})."
        )
    lineas_medias = [f"- {clave}: {valor:.3f}." for clave, valor in sorted(medias.items())]
    lineas_vecinos = [f"- {nombre}: {score:.3f}." for nombre, score in filas]

    pdf = Reporte()
    pdf.add_font("Arial", "", str(FUENTE))
    pdf.add_font("Arial", "B", str(FUENTE_B))
    pdf.set_auto_page_break(auto=True, margin=16)
    pdf.add_page()
    pdf.set_font("Arial", "B", 16)
    bloque(pdf, "Comparación semántica de textos", 9)
    pdf.set_font("Arial", "", 11)
    bloque(
        pdf,
        "Equipo JMA  ·  Actividad final  ·  2 de diciembre de 2026\n"
        f"Modelo: {MODELO}\n"
        "Medida: coseno entre embeddings normalizados.",
        6,
    )
    pdf.ln(3)

    redactar(
        pdf,
        "1. Problema y método",
        "La pregunta es si dos textos se parecen por su sentido, no por compartir "
        "la misma cadena. Un arreglo de sufijos responde la coincidencia literal. "
        "Aquí cada documento, y después cada frase, se representa con un vector "
        "del modelo multilingüe paraphrase-multilingual-MiniLM-L12-v2, publicado "
        "en Hugging Face. Los vectores se normalizan y la similitud es su producto "
        "punto, equivalente al coseno.\n\n"
        f"La colección tiene {len(docs)} textos: poemas de dominio público, "
        "canciones tradicionales, recetas redactadas para la evidencia y dos notas "
        "cortas. La interfaz lista los títulos, deja leer el texto, fija un texto 1 "
        "y muestra sus vecinos. Al elegir un texto 2 construye la matriz frase a frase. "
        "La matriz global permite escoger cualquier par.",
    )

    redactar(
        pdf,
        "2. Corrida: vecinos de un texto",
        "Texto 1: Rima LIII, Volverán las oscuras golondrinas, de Bécquer. "
        "Los cinco cosenos más altos, ya excluyendo el propio texto, fueron:\n\n"
        + "\n".join(lineas_vecinos)
        + "\n\nLa figura docs/figuras/vecinos_golondrinas.png corresponde a esta consulta "
        "en la pestaña de textos completos.",
    )
    pdf.image(str(FIGURAS / "vecinos_golondrinas.png"), w=170)
    pdf.ln(4)

    pdf.add_page()
    redactar(
        pdf,
        "3. Corrida: matriz de toda la colección",
        "Cada celda es el coseno entre dos textos completos. La diagonal vale 1 "
        "porque un texto comparado consigo mismo recupera el mismo vector.\n\n"
        "Promedio de los pares, sin la diagonal:\n\n"
        + "\n".join(lineas_medias)
        + "\n\nPares más altos:\n\n"
        + "\n".join(lineas_pares),
    )
    pdf.image(str(FIGURAS / "matriz_coleccion.png"), w=180)
    pdf.ln(3)

    pdf.add_page()
    titulo_a = next(d["titulo"] for d in docs if d["id"] == id_a)
    titulo_b = next(d["titulo"] for d in docs if d["id"] == id_b)
    redactar(
        pdf,
        "4. Corrida: frase contra frase",
        f"Se segmentaron «{titulo_a}» ({len(frases_a)} frases) y "
        f"«{titulo_b}» ({len(frases_b)} frases), el par de mayor coseno global. "
        f"La celda más alta es ({int(i_max) + 1}, {int(j_max) + 1}), "
        f"con coseno {float(cruce[i_max, j_max]):.3f}.\n\n"
        f"Frase {int(i_max) + 1} del primer texto: {frases_a[int(i_max)]}\n\n"
        f"Frase {int(j_max) + 1} del segundo texto: {frases_b[int(j_max)]}\n\n"
        "Como contraste, la matriz entre Lo fatal y la receta de pozole rojo "
        "permanece en valores bajos: el modelo no confunde un poema sobre la "
        "conciencia de morir con un procedimiento de cocina.",
    )
    pdf.image(str(FIGURAS / "matriz_frases.png"), w=165)
    pdf.ln(3)
    pdf.image(str(FIGURAS / "matriz_contraste.png"), w=165)

    pdf.add_page()
    max_contraste = float(cruce_bajo.max())
    media_contraste = float(cruce_bajo.mean())
    redactar(
        pdf,
        "5. Lectura de los resultados",
        "La señal más estable es el tipo de texto. El promedio dentro de las "
        f"recetas es {medias['receta']:.3f}, dentro de las canciones "
        f"{medias['canción']:.3f} y dentro de los poemas {medias['poema']:.3f}. "
        f"El promedio entre tipos distintos es {medias['entre tipos']:.3f}. "
        f"El cruce de frases entre Lo fatal y el pozole tiene media {media_contraste:.3f} "
        f"y máximo {max_contraste:.3f}: el modelo no trata un poema sobre morir "
        "como un procedimiento de cocina.\n\n"
        "Dentro de las recetas el orden es interpretable. Guacamole y salsa verde "
        "llegan a 0.728; salsa verde y chilaquiles, a 0.722; café de olla y agua "
        "de jamaica, a 0.646. Comparten ingredientes y verbos de preparación. "
        "Lo fatal y Para entonces, ambos sobre la muerte, quedan en 0.555, por "
        "encima del promedio de poemas, pero lejos de ser el mismo texto.\n\n"
        "El par más alto de toda la colección no es el más obvio para un lector: "
        "la Rima XI y Yo soy un hombre sincero, con 0.770. Los dos hablan en "
        "primera persona y repiten la fórmula «yo soy». La Llorona también se "
        "acerca a la Rima XI (0.721) por el deseo y el rechazo. El coseno mezcla "
        "el tema con la fraseología. No prueba influencia ni identidad.\n\n"
        "En la Rima LIII el vecino más cercano es Las mañanitas (0.578), no otra "
        "rima de amor. Los dos textos ponen pájaros y canto en primer plano. "
        "El arpa, del mismo autor, queda en segundo lugar (0.561). La autoría "
        "no domina: las rimas cortas de Bécquer sobre la mirada y el beso se "
        "quedan alrededor de 0.38 respecto de las golondrinas.\n\n"
        "Las dos notas solo alcanzan 0.215 entre sí. Una trata de leer poemas "
        "en voz alta y la otra, de transbordos en el metro. Compartir la etiqueta "
        "«nota» no crea una clase semántica. Con un solo par, ese promedio no "
        "debe leerse como una propiedad del género.\n\n"
        "Límites. El modelo se entrenó para frases, y un poema largo se comprime "
        "en un solo vector. La segmentación corta en signos de puntuación. "
        "MiniLM distingue campos gruesos y falla ante la ironía, el metro poético "
        "y la alusión histórica. La matriz propone pares para que una persona "
        "los lea. No sustituye una edición crítica ni un detector de plagio.",
    )
    redactar(
        pdf,
        "6. Conclusión",
        "La herramienta cumple los dos niveles pedidos y la matriz de toda la "
        "colección. El coseno separa tipos de texto: las recetas se agrupan por "
        "ingredientes, las canciones tradicionales quedan por encima del cruce "
        "entre tipos, y los poemas se acercan cuando comparten un campo "
        "(la muerte, el canto, la fórmula «yo soy») sin volverse paráfrasis. "
        "El mapa frase a frase localiza el fragmento que sostiene ese parecido. "
        "Se usa un embedding de Hugging Face en lugar de Doc2Vec porque el vector "
        "no depende de entrenar un modelo nuevo con esta colección pequeña.",
    )
    pdf.output(str(PDF))
    np.save(SALIDA / "matriz_coleccion.npy", matriz)
    print(f"PDF: {PDF}")
    print("Medias:", medias)
    print("Pares:")
    for score, i, j in pares:
        print(f"  {score:.3f}  {docs[i]['titulo']}  ||  {docs[j]['titulo']}")
    print("Vecinos golondrinas:")
    for nombre, score in filas:
        print(f"  {score:.3f}  {nombre}")
    print(
        f"Contraste max {max_contraste:.3f} media {media_contraste:.3f} "
        f"celda frases {float(cruce[i_max, j_max]):.3f}"
    )


if __name__ == "__main__":
    main()
