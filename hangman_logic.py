"""Funções independentes da interface para o Jogo da Forca."""

from __future__ import annotations

import json
import random
import unicodedata
from pathlib import Path
from typing import Iterable


def normalizar_palavra(texto: str) -> str:
    """Converte texto em letras A-Z, removendo espaços e acentos."""
    texto_sem_acentos = unicodedata.normalize("NFD", texto.strip())
    sem_marcas = "".join(
        caractere
        for caractere in texto_sem_acentos
        if unicodedata.category(caractere) != "Mn"
    )
    return "".join(
        caractere.upper()
        for caractere in sem_marcas
        if "A" <= caractere.upper() <= "Z"
    )


def carregar_palavras(arquivo: str | Path) -> list[str]:
    """Lê uma palavra por linha e normaliza o conteúdo do arquivo."""
    caminho = Path(arquivo)
    palavras = []

    with caminho.open("r", encoding="utf-8") as arquivo_texto:
        for linha in arquivo_texto:
            palavra = normalizar_palavra(linha)
            if palavra:
                palavras.append(palavra)

    if not palavras:
        raise ValueError(f"Nenhuma palavra válida encontrada em {caminho}.")

    return palavras


def escolher_palavra(lista: Iterable[str]) -> str:
    """Escolhe uma palavra aleatória de uma coleção não vazia."""
    palavras = list(lista)
    if not palavras:
        raise ValueError("A lista de palavras está vazia.")
    return random.choice(palavras)


def atualizar_display(palavra: str, letras_tentadas: Iterable[str]) -> str:
    """Retorna a palavra com letras descobertas e espaços ocultos."""
    palavra_normalizada = normalizar_palavra(palavra)
    tentadas = {normalizar_palavra(letra) for letra in letras_tentadas}
    letras_descobertas = [
        letra if letra in tentadas else "_"
        for letra in palavra_normalizada
    ]
    return " ".join(letras_descobertas)


def verificar_vitoria(palavra: str, letras_tentadas: Iterable[str]) -> bool:
    """Confere se todas as letras distintas da palavra foram descobertas."""
    letras_da_palavra = set(normalizar_palavra(palavra))
    tentadas = {normalizar_palavra(letra) for letra in letras_tentadas}
    return bool(letras_da_palavra) and letras_da_palavra.issubset(tentadas)


def obter_letra_dica(palavra: str, letras_tentadas: Iterable[str]) -> str | None:
    """Escolhe uma letra ainda não revelada para a dica da partida."""
    letras_da_palavra = list(dict.fromkeys(normalizar_palavra(palavra)))
    tentadas = {normalizar_palavra(letra) for letra in letras_tentadas}
    disponiveis = [letra for letra in letras_da_palavra if letra not in tentadas]
    return random.choice(disponiveis) if disponiveis else None


def carregar_estatisticas(arquivo: str | Path) -> dict[str, int]:
    """Lê vitórias e derrotas; retorna zeros se o arquivo ainda não existe."""
    caminho = Path(arquivo)
    padrao = {"vitorias": 0, "derrotas": 0}

    try:
        dados = json.loads(caminho.read_text(encoding="utf-8"))
        return {
            "vitorias": max(0, int(dados.get("vitorias", 0))),
            "derrotas": max(0, int(dados.get("derrotas", 0))),
        }
    except (OSError, json.JSONDecodeError, TypeError, ValueError):
        return padrao


def salvar_estatisticas(
    vitorias: int,
    derrotas: int,
    arquivo: str | Path,
) -> None:
    """Salva as estatísticas em JSON, criando a pasta se necessário."""
    caminho = Path(arquivo)
    caminho.parent.mkdir(parents=True, exist_ok=True)
    dados = {
        "vitorias": max(0, int(vitorias)),
        "derrotas": max(0, int(derrotas)),
    }
    caminho.write_text(
        json.dumps(dados, ensure_ascii=False, indent=2) + "\n",
        encoding="utf-8",
    )
