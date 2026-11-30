import sys
import tempfile
import unittest
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1]))

from hangman_logic import (  # noqa: E402
    atualizar_display,
    carregar_estatisticas,
    carregar_palavras,
    normalizar_palavra,
    obter_letra_dica,
    salvar_estatisticas,
    verificar_vitoria,
)


class TesteLogicaDaForca(unittest.TestCase):
    def test_normaliza_acentos_e_letras(self):
        self.assertEqual(normalizar_palavra(" Coração! "), "CORACAO")

    def test_display_esconde_e_revela_letras_repetidas(self):
        self.assertEqual(atualizar_display("ARARA", {"A"}), "A _ A _ A")

    def test_vitoria_exige_todas_as_letras(self):
        self.assertFalse(verificar_vitoria("CASA", {"C", "A"}))
        self.assertTrue(verificar_vitoria("CASA", {"C", "A", "S"}))

    def test_dica_revela_letra_ainda_nao_tentada(self):
        dica = obter_letra_dica("CASA", {"C", "A"})
        self.assertEqual(dica, "S")
        self.assertIsNone(obter_letra_dica("CASA", {"C", "A", "S"}))

    def test_arquivo_tem_mais_de_cinquenta_palavras(self):
        arquivo = Path(__file__).resolve().parents[1] / "palavras.txt"
        palavras = carregar_palavras(arquivo)
        self.assertGreaterEqual(len(palavras), 50)
        self.assertTrue(all(palavra.isalpha() for palavra in palavras))

    def test_estatisticas_sao_salvas_e_carregadas(self):
        with tempfile.TemporaryDirectory() as pasta:
            arquivo = Path(pasta) / "dados" / "estatisticas.json"
            self.assertEqual(
                carregar_estatisticas(arquivo),
                {"vitorias": 0, "derrotas": 0},
            )
            salvar_estatisticas(3, 2, arquivo)
            self.assertEqual(
                carregar_estatisticas(arquivo),
                {"vitorias": 3, "derrotas": 2},
            )


if __name__ == "__main__":
    unittest.main()
