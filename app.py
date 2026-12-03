"""
===============================================================
 Program : Comparación semántica de textos
 Author  : Angel Jimenez Morales - A01735807, Polo Rivera Cortes - A01739901
 Date    : 2026-12-04
 Version : 1.0
===============================================================
Description:
    Interfaz Streamlit para comparar textos completos y frases
    con embeddings de Hugging Face y similitud coseno.

Dependencies:
    - streamlit, plotly, numpy, sentence-transformers
===============================================================
"""

from __future__ import annotations

import sys
from pathlib import Path

import numpy as np
import plotly.graph_objects as go
import streamlit as st

RAIZ = Path(__file__).resolve().parent
if str(RAIZ) not in sys.path:
    sys.path.insert(0, str(RAIZ))

from src.corpus import documentos, frases_por_documento, por_id, tipos
from src.embeddings import MODELO, codificar_frases, asegurar_cache, cargar_modelo
from src.similarity import mas_similares, matriz_coseno

TINTA = "#1c1915"
PAPEL = "#f6f1e7"
BOSQUE = "#1f4d3a"
ARENA = "#eba930"


def inyectar_estilo() -> None:
    """Aplica la tipografía y los colores de la interfaz."""
    st.markdown(
        f"""
        <style>
        @import url('https://fonts.googleapis.com/css2?family=Fraunces:opsz,wght@9..144,520;9..144,650&family=Source+Sans+3:wght@400;600&display=swap');
        html, body, [class*="css"] {{
            font-family: "Source Sans 3", sans-serif;
            color: {TINTA};
        }}
        .stApp {{ background: {PAPEL}; }}
        h1, h2, h3, [data-testid="stMarkdown"] p, [data-testid="stCaptionContainer"] {{
            font-family: Fraunces, Georgia, serif;
            color: {TINTA} !important;
        }}
        h1, h2, h3 {{
            font-family: Fraunces, Georgia, serif !important;
            letter-spacing: -0.02em;
        }}
        [data-testid="stSidebar"] h2 {{
            color: {PAPEL} !important;
        }}
        .stTabs [role="tab"][aria-selected="false"],
        .stTabs [role="tab"][aria-selected="false"] * {{
            color: {TINTA} !important;
        }}
        [data-testid="stSidebar"] [data-testid="stCaptionContainer"],
        [data-testid="stSidebar"] [data-testid="stCaptionContainer"] *,
        [data-testid="stSidebar"] [data-testid="stMarkdownContainer"] p,
        [data-testid="stSidebar"] [data-testid="stMarkdownContainer"] strong,
        [data-testid="stSidebar"] [data-testid="stMarkdownContainer"] li {{
            color: {PAPEL} !important;
        }}
        [data-testid="stWidgetLabel"],
        [data-testid="stWidgetLabel"] *,
        [data-testid="stMetricLabel"],
        [data-testid="stMetricLabel"] *,
        [data-testid="stMetricValue"],
        [data-testid="stMetricValue"] * {{
            color: {TINTA} !important;
        }}
        .bloque-titulo {{
            border-bottom: 1px solid {ARENA};
            padding-bottom: 0.6rem;
            margin-bottom: 0.8rem;
        }}
        .ficha {{
            background: white;
            border: 1px solid {ARENA};
            border-left: 4px solid {BOSQUE};
            padding: 0.9rem 1rem;
            margin-bottom: 0.7rem;
        }}
        .meta {{ color: #5c564c; font-size: 0.92rem; }}
        .texto-cuerpo {{ color: {BOSQUE} !important; }}
        .frase-caja {{
            background: white;
            border: 1px solid {ARENA};
            padding: 0.8rem 1rem;
            min-height: 7rem;
        }}
        </style>
        """,
        unsafe_allow_html=True,
    )


@st.cache_resource(show_spinner="Cargando el modelo de embeddings…")
def modelo():
    """Conserva el modelo en memoria entre interacciones."""
    return cargar_modelo()


@st.cache_data(show_spinner="Calculando la matriz de la colección…")
def matriz_documentos() -> tuple[list[str], np.ndarray]:
    """Embeddings de los textos completos y su matriz de coseno."""
    cache = asegurar_cache(modelo())
    return cache["ids"], matriz_coseno(cache["vectores"])


@st.cache_data(show_spinner="Segmentando y comparando frases…")
def matriz_frases(id_a: str, id_b: str) -> tuple[list[str], list[str], np.ndarray]:
    """Matriz de similitud entre las frases de dos textos."""
    frases_a, vec_a = codificar_frases(modelo(), id_a)
    frases_b, vec_b = codificar_frases(modelo(), id_b)
    if len(frases_a) == 0 or len(frases_b) == 0:
        vacia = np.zeros((len(frases_a), len(frases_b)), dtype=np.float32)
        return frases_a, frases_b, vacia
    return frases_a, frases_b, matriz_coseno(vec_a, vec_b)


def recorte(texto: str, largo: int = 42) -> str:
    """Acorta una etiqueta para los ejes del mapa."""
    texto = " ".join(texto.split())
    if len(texto) <= largo:
        return texto
    return texto[: largo - 1] + "…"


def mapa_calor(matriz: np.ndarray, eje_x: list[str], eje_y: list[str], titulo: str) -> go.Figure:
    """Construye un mapa de calor con la escala de la lectura impresa."""
    fig = go.Figure(
        data=go.Heatmap(
            z=matriz,
            x=eje_x,
            y=eje_y,
            colorscale=[
                [0.0, "#f6f1e7"],
                [0.45, "#e7b59a"],
                [0.75, "#c4653a"],
                [1.0, "#7a2e16"],
            ],
            zmin=0,
            zmax=1,
            colorbar={
                "title": {"text": "coseno", "font": {"color": TINTA}},
                "tickfont": {"color": TINTA},
                "tickformat": ".2f",
            },
            hovertemplate="fila: %{y}<br>columna: %{x}<br>similitud: %{z:.3f}<extra></extra>",
        )
    )
    fig.update_layout(
        template="plotly_white",
        title={"text": titulo, "font": {"family": "Georgia, serif", "size": 18, "color": TINTA}},
        paper_bgcolor=PAPEL,
        plot_bgcolor="white",
        margin={"l": 10, "r": 10, "t": 48, "b": 10},
        font={"color": TINTA, "size": 11},
        xaxis={"side": "bottom", "tickangle": -40, "tickfont": {"color": TINTA}},
        yaxis={"autorange": "reversed", "tickfont": {"color": TINTA}},
        height=max(460, 26 * max(len(eje_y), 8)),
    )
    return fig


def puntos_de(estado) -> list:
    """Saca la lista de puntos de un estado de selección de Plotly."""
    if estado is None:
        return []
    if isinstance(estado, dict):
        seleccion = estado.get("selection", estado)
        if isinstance(seleccion, dict):
            return list(seleccion.get("points") or [])
        return []
    seleccion = getattr(estado, "selection", None)
    if seleccion is None:
        return []
    if isinstance(seleccion, dict):
        return list(seleccion.get("points") or [])
    return list(getattr(seleccion, "points", []) or [])


def indice_de(valor, etiquetas: list[str]) -> int | None:
    """Traduce una coordenada del mapa al índice de su eje."""
    if isinstance(valor, str) and valor in etiquetas:
        return etiquetas.index(valor)
    if isinstance(valor, (int, np.integer)) and 0 <= int(valor) < len(etiquetas):
        return int(valor)
    if isinstance(valor, float) and valor.is_integer() and 0 <= int(valor) < len(etiquetas):
        return int(valor)
    return None


def celda(estado, etiquetas_x: list[str], etiquetas_y: list[str]) -> tuple[int, int] | None:
    """Devuelve (fila, columna) del primer punto seleccionado."""
    puntos = puntos_de(estado)
    if not puntos:
        return None
    punto = puntos[0]
    if not isinstance(punto, dict):
        punto = getattr(punto, "__dict__", {})
    fila = indice_de(punto.get("y"), etiquetas_y)
    columna = indice_de(punto.get("x"), etiquetas_x)
    if fila is None or columna is None:
        crudo = punto.get("point_index", punto.get("point_number"))
        if isinstance(crudo, (list, tuple)) and len(crudo) >= 2:
            fila = indice_de(crudo[0], etiquetas_y)
            columna = indice_de(crudo[1], etiquetas_x)
    if fila is None or columna is None:
        return None
    return fila, columna


def ficha(doc: dict) -> None:
    """Muestra autor, tipo y texto de un documento."""
    st.markdown(
        f"""
        <div class="ficha">
            <div class="meta">{doc["tipo"]} · {doc["autor"]}</div>
            <h3 style="margin:0.15rem 0 0.5rem 0;color:#1c1915;">{doc["titulo"]}</h3>
            <div class="texto-cuerpo">{doc["texto"]}</div>
        </div>
        """,
        unsafe_allow_html=True,
    )


def fijar_texto(clave: str, doc_id: str) -> None:
    """Callback: actualiza el selector antes de que Streamlit lo dibuje."""
    st.session_state[clave] = doc_id


def main() -> None:
    """Construye las cuatro vistas de la herramienta."""
    st.set_page_config(
        page_title="Comparación semántica de textos",
        page_icon="¶",
        layout="wide",
    )
    inyectar_estilo()
    docs = documentos()
    ids = [doc["id"] for doc in docs]
    etiquetas = {doc["id"]: doc["titulo"] for doc in docs}
    ids_doc, matriz = matriz_documentos()
    if ids_doc != ids:
        st.error("La caché de embeddings no coincide con la colección.")
        st.stop()

    st.session_state.setdefault("texto_1", ids[0])
    st.session_state.setdefault("texto_2", ids[1])

    cortos = [f"{n + 1}. {recorte(etiquetas[doc_id], 26)}" for n, doc_id in enumerate(ids)]
    par = celda(st.session_state.get("mapa_global"), cortos, cortos)
    firma_par = None if par is None else f"{par[0]}-{par[1]}"
    if firma_par and firma_par != st.session_state.get("_firma_global"):
        st.session_state._firma_global = firma_par
        st.session_state.texto_1 = ids[par[0]]
        st.session_state.texto_2 = ids[par[1]]

    st.markdown(
        f"""
        <div class="bloque-titulo">
            <div class="meta">Actividad final · Equipo 9 · {MODELO.split("/")[-1]}</div>
            <h1>Comparación semántica de textos</h1>
        </div>
        """,
        unsafe_allow_html=True,
    )

    with st.sidebar:
        st.header("Par en lectura")
        st.selectbox(
            "Texto 1",
            ids,
            format_func=lambda doc_id: etiquetas[doc_id],
            key="texto_1",
        )
        st.selectbox(
            "Texto 2",
            ids,
            format_func=lambda doc_id: etiquetas[doc_id],
            key="texto_2",
        )
        n_vecinos = st.slider("Textos similares a mostrar", min_value=3, max_value=8, value=5)
        st.caption(
            "Cada texto es un vector del modelo. "
            "La similitud es el coseno: 1 coincide en sentido y 0 es ortogonal."
        )
        st.markdown(f"**Colección:** {len(docs)} textos")
        for tipo in tipos():
            cuenta = sum(1 for doc in docs if doc["tipo"] == tipo)
            st.markdown(f"- {tipo}: {cuenta}")

    texto_1 = st.session_state.texto_1
    texto_2 = st.session_state.texto_2
    explorar, nivel_1, nivel_2, global_tab = st.tabs(
        [
            "Colección",
            "1 · Textos completos",
            "2 · Frase a frase",
            "Matriz de la colección",
        ]
    )

    with explorar:
        st.write("Elige un título para leerlo. Desde aquí puedes fijarlo como texto 1 o como texto 2.")
        filtro = st.selectbox("Tipo", ["todos", *tipos()])
        visibles = [doc for doc in docs if filtro == "todos" or doc["tipo"] == filtro]
        elegido = st.selectbox("Título", visibles, format_func=lambda doc: doc["titulo"])
        ficha(elegido)
        col_a, col_b = st.columns(2)
        col_a.button(
            "Usar como texto 1",
            width="stretch",
            on_click=fijar_texto,
            args=("texto_1", elegido["id"]),
        )
        col_b.button(
            "Usar como texto 2",
            width="stretch",
            on_click=fijar_texto,
            args=("texto_2", elegido["id"]),
        )

    with nivel_1:
        st.write(
            "El texto 1 de la barra lateral es la referencia. "
            "La lista ordena el resto de la colección por coseno."
        )
        ficha(por_id(texto_1))
        vecinos = mas_similares(matriz, ids, texto_1, n_vecinos)
        st.subheader(f"{n_vecinos} textos más similares")
        for doc_id, score in vecinos:
            vecino = por_id(doc_id)
            c1, c2 = st.columns([5, 2])
            c1.markdown(
                f"**{vecino['titulo']}** · {score:.3f}  \n"
                f"<span class='meta'>{vecino['tipo']} · {vecino['autor']}</span>",
                unsafe_allow_html=True,
            )
            c2.button(
                "Elegir como texto 2",
                key=f"vecino_{doc_id}",
                on_click=fijar_texto,
                args=("texto_2", doc_id),
            )

    with nivel_2:
        doc_a = por_id(texto_1)
        doc_b = por_id(texto_2)
        st.write(
            f"Texto 1: **{doc_a['titulo']}**. Texto 2: **{doc_b['titulo']}**. "
            "Cada celda es el coseno entre la frase i y la frase j. "
            "Elige la celda en el mapa o en las listas."
        )
        frases_a, frases_b, cruce = matriz_frases(texto_1, texto_2)
        if cruce.size == 0:
            st.warning("Alguno de los textos no produjo frases.")
        else:
            etiquetas_y = [f"{i + 1}. {recorte(frase)}" for i, frase in enumerate(frases_a)]
            etiquetas_x = [f"{j + 1}. {recorte(frase)}" for j, frase in enumerate(frases_b)]
            clic = celda(st.session_state.get("mapa_frases"), etiquetas_x, etiquetas_y)
            firma_clic = None if clic is None else f"{texto_1}:{texto_2}:{clic[0]}-{clic[1]}"
            if firma_clic and firma_clic != st.session_state.get("_firma_frases"):
                st.session_state._firma_frases = firma_clic
                st.session_state.frase_i = clic[0]
                st.session_state.frase_j = clic[1]
            st.session_state.setdefault("frase_i", 0)
            st.session_state.setdefault("frase_j", 0)
            st.session_state.frase_i = min(int(st.session_state.frase_i), len(frases_a) - 1)
            st.session_state.frase_j = min(int(st.session_state.frase_j), len(frases_b) - 1)
            fig = mapa_calor(cruce, etiquetas_x, etiquetas_y, "Similitud frase a frase")
            st.plotly_chart(
                fig,
                width="stretch",
                on_select="rerun",
                selection_mode="points",
                key="mapa_frases",
            )
            d1, d2 = st.columns(2)
            i_sel = d1.selectbox(
                "Frase i del texto 1",
                range(len(frases_a)),
                format_func=lambda i: etiquetas_y[i],
                key="frase_i",
            )
            j_sel = d2.selectbox(
                "Frase j del texto 2",
                range(len(frases_b)),
                format_func=lambda j: etiquetas_x[j],
                key="frase_j",
            )
            st.metric("Similitud de la celda", f"{float(cruce[i_sel, j_sel]):.3f}")
            p1, p2 = st.columns(2)
            p1.markdown(
                f"<div class='frase-caja'><div class='meta'>Texto 1 · frase {i_sel + 1}</div>"
                f"<p>{frases_a[i_sel]}</p></div>",
                unsafe_allow_html=True,
            )
            p2.markdown(
                f"<div class='frase-caja'><div class='meta'>Texto 2 · frase {j_sel + 1}</div>"
                f"<p>{frases_b[j_sel]}</p></div>",
                unsafe_allow_html=True,
            )

    with global_tab:
        st.write(
            "Cada celda compara dos textos completos. "
            "Al hacer clic, ese par pasa a la barra lateral y queda listo para la vista frase a frase."
        )
        fig = mapa_calor(matriz, cortos, cortos, "Similitud entre todos los textos")
        fig.update_layout(height=820)
        st.plotly_chart(
            fig,
            width="stretch",
            on_select="rerun",
            selection_mode="points",
            key="mapa_global",
        )
        i_sel = ids.index(texto_1)
        j_sel = ids.index(texto_2)
        st.metric("Coseno entre los dos textos de la barra", f"{float(matriz[i_sel, j_sel]):.3f}")
        f1, f2 = st.columns(2)
        with f1:
            ficha(por_id(texto_1))
        with f2:
            ficha(por_id(texto_2))

    frases = frases_por_documento()
    st.caption(
        f"{sum(len(v) for v in frases.values())} frases en la colección. "
        "Los vectores de documento se reutilizan desde cache/."
    )


if __name__ == "__main__":
    main()
