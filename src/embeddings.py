"""Embeddings de documentos con un modelo de Hugging Face y caché local."""

from __future__ import annotations

import json
from pathlib import Path

import numpy as np

from src.corpus import documentos, frases_por_documento

RAIZ = Path(__file__).resolve().parents[1]
CACHE = RAIZ / "cache" / "documentos.npz"
META = RAIZ / "cache" / "meta.json"
MODELO = "sentence-transformers/paraphrase-multilingual-MiniLM-L12-v2"


def cargar_modelo():
    """Carga el codificador de frases. La primera vez descarga los pesos."""
    from sentence_transformers import SentenceTransformer

    return SentenceTransformer(MODELO)


def codificar(modelo, textos: list[str]) -> np.ndarray:
    """Devuelve vectores L2-normalizados, uno por texto."""
    vectores = modelo.encode(
        textos,
        normalize_embeddings=True,
        convert_to_numpy=True,
        show_progress_bar=False,
    )
    return np.asarray(vectores, dtype=np.float32)


def construir_cache(modelo=None) -> dict:
    """Calcula y guarda el embedding de cada documento completo."""
    if modelo is None:
        modelo = cargar_modelo()
    docs = documentos()
    vectores = codificar(modelo, [doc["texto"] for doc in docs])
    CACHE.parent.mkdir(parents=True, exist_ok=True)
    np.savez_compressed(CACHE, vectores=vectores)
    meta = {
        "modelo": MODELO,
        "ids": [doc["id"] for doc in docs],
        "titulos": [doc["titulo"] for doc in docs],
    }
    META.write_text(json.dumps(meta, ensure_ascii=False, indent=2), encoding="utf-8")
    return {"vectores": vectores, **meta}


def cargar_cache() -> dict | None:
    """Lee la caché si corresponde al modelo y al orden actual de la colección."""
    if not CACHE.exists() or not META.exists():
        return None
    meta = json.loads(META.read_text(encoding="utf-8"))
    ids = [doc["id"] for doc in documentos()]
    if meta.get("modelo") != MODELO or meta.get("ids") != ids:
        return None
    datos = np.load(CACHE)
    return {"vectores": datos["vectores"], **meta}


def asegurar_cache(modelo=None) -> dict:
    """Usa la caché o la reconstruye."""
    cache = cargar_cache()
    if cache is not None:
        return cache
    return construir_cache(modelo)


def codificar_frases(modelo, doc_id: str) -> tuple[list[str], np.ndarray]:
    """Segmenta un documento y devuelve el embedding de cada frase."""
    frases = frases_por_documento()[doc_id]
    if not frases:
        return [], np.zeros((0, 0), dtype=np.float32)
    return frases, codificar(modelo, frases)
