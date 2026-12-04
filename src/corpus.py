"""Carga de la colección y segmentación en frases."""

from __future__ import annotations

import re
from functools import lru_cache

from corpus.coleccion import TEXTOS

_ELIPSIS = "\uE000"


def documentos() -> list[dict]:
    """Devuelve la colección en el orden publicado."""
    return list(TEXTOS)


def por_id(doc_id: str) -> dict:
    """Busca un documento por su identificador."""
    for doc in TEXTOS:
        if doc["id"] == doc_id:
            return doc
    raise KeyError(doc_id)


def tipos() -> list[str]:
    """Lista los tipos presentes, en orden de aparición.""" 
    vistos: list[str] = []
    for doc in TEXTOS:
        if doc["tipo"] not in vistos:
            vistos.append(doc["tipo"])
    return vistos


def segmentar_frases(texto: str) -> list[str]:
    """Parte un texto en frases.

    Los saltos de verso se tratan como espacios. Los puntos suspensivos
    no cortan la frase. Los fragmentos muy cortos se unen a la frase previa.
    """
    plano = texto.replace("\r\n", "\n").replace("\r", "\n")
    plano = re.sub(r"\s+", " ", plano).strip()
    if not plano:
        return []
    protegido = plano.replace("...", _ELIPSIS).replace("…", _ELIPSIS)
    partes = re.split(r"(?<=[.!?])\s+", protegido)
    frases: list[str] = []
    for parte in partes:
        frase = parte.replace(_ELIPSIS, "…").strip(" \t")
        if not frase:
            continue
        if frases and len(frase) < 18:
            frases[-1] = f"{frases[-1]} {frase}".strip()
        else:
            frases.append(frase)
    return frases


@lru_cache(maxsize=1)
def frases_por_documento() -> dict[str, list[str]]:
    """Segmenta cada texto una sola vez."""
    return {doc["id"]: segmentar_frases(doc["texto"]) for doc in TEXTOS}
