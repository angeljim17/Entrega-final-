"""Pruebas de segmentación y de la consulta de vecinos."""

from __future__ import annotations

import sys
import unittest
from pathlib import Path

import numpy as np

RAIZ = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(RAIZ))

from src.corpus import documentos, segmentar_frases
from src.similarity import mas_similares, matriz_coseno, media_por_grupo


class Segmentacion(unittest.TestCase):
    def test_parte_oraciones_y_conserva_elipsis(self):
        texto = "Volverán las golondrinas. Esas… no volverán. ¿Y tú me lo preguntas?"
        frases = segmentar_frases(texto)
        self.assertEqual(len(frases), 3)
        self.assertIn("…", frases[1])

    def test_une_versos_en_una_frase(self):
        texto = "Por una mirada, un mundo.\nPor una sonrisa, un cielo."
        frases = segmentar_frases(texto)
        self.assertEqual(len(frases), 2)
        self.assertNotIn("\n", frases[0])

    def test_coleccion_tiene_frases(self):
        for doc in documentos():
            frases = segmentar_frases(doc["texto"])
            self.assertGreaterEqual(len(frases), 1, doc["id"])


class Coseno(unittest.TestCase):
    def test_identico_es_uno(self):
        vectores = np.array([[1.0, 0.0], [0.0, 1.0]], dtype=np.float32)
        matriz = matriz_coseno(vectores)
        self.assertAlmostEqual(float(matriz[0, 0]), 1.0)
        self.assertAlmostEqual(float(matriz[0, 1]), 0.0)

    def test_vecinos_excluyen_el_origen(self):
        matriz = np.array(
            [
                [1.0, 0.9, 0.2],
                [0.9, 1.0, 0.1],
                [0.2, 0.1, 1.0],
            ]
        )
        vecinos = mas_similares(matriz, ["a", "b", "c"], "a", 2)
        self.assertEqual([doc_id for doc_id, _ in vecinos], ["b", "c"])

    def test_media_separa_grupos(self):
        matriz = np.array(
            [
                [1.0, 0.8, 0.1],
                [0.8, 1.0, 0.1],
                [0.1, 0.1, 1.0],
            ]
        )
        medias = media_por_grupo(matriz, ["poema", "poema", "receta"])
        self.assertGreater(medias["poema"], medias["entre tipos"])


if __name__ == "__main__":
    unittest.main()
