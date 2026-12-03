"""Similitud coseno y consultas sobre las matrices."""

from __future__ import annotations

import numpy as np


def matriz_coseno(origen: np.ndarray, destino: np.ndarray | None = None) -> np.ndarray:
    """Coseno entre filas ya normalizadas.

    Si destino es None, calcula la matriz cuadrada de origen contra sí mismo.
    """
    if destino is None:
        return origen @ origen.T
    return origen @ destino.T


def mas_similares(
    similitudes: np.ndarray,
    ids: list[str],
    origen_id: str,
    n: int,
) -> list[tuple[str, float]]:
    """Devuelve los n identificadores distintos de origen, de mayor a menor."""
    indice = ids.index(origen_id)
    orden = np.argsort(-similitudes[indice])
    salida: list[tuple[str, float]] = []
    for pos in orden:
        doc_id = ids[int(pos)]
        if doc_id == origen_id:
            continue
        salida.append((doc_id, float(similitudes[indice, int(pos)])))
        if len(salida) >= n:
            break
    return salida


def media_por_grupo(
    matriz: np.ndarray,
    grupos: list[str],
) -> dict[str, float]:
    """Promedio de similitud dentro de cada grupo y entre grupos distintos.

    La diagonal no entra en los promedios.
    """
    n = len(grupos)
    acum: dict[str, list[float]] = {}
    for i in range(n):
        for j in range(i + 1, n):
            clave = grupos[i] if grupos[i] == grupos[j] else "entre tipos"
            acum.setdefault(clave, []).append(float(matriz[i, j]))
    return {clave: float(np.mean(valores)) for clave, valores in acum.items()}
