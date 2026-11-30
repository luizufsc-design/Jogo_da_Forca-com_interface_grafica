"""Jogo da Forca com interface gráfica para a tarefa INE5201."""

from __future__ import annotations

import string
from pathlib import Path

try:
    import PySimpleGUI as sg
except ImportError:
    try:
        import FreeSimpleGUI as sg
    except ImportError as erro:
        raise SystemExit(
            "Dependência gráfica ausente. Execute: "
            "python -m pip install -r requirements.txt"
        ) from erro

from hangman_logic import (
    atualizar_display,
    carregar_estatisticas,
    carregar_palavras,
    escolher_palavra,
    obter_letra_dica,
    salvar_estatisticas,
    verificar_vitoria,
)


ALFABETO = string.ascii_uppercase
MAX_ERROS = 6
TAMANHO_GRAFICO = (360, 290)


def desenhar_boneco(grafico: sg.Graph, erros: int) -> None:
    """Desenha a forca e até seis partes do boneco."""
    grafico.erase()

    # Estrutura da forca.
    grafico.draw_line((35, 25), (145, 25), color="#6b4f3a", width=5)
    grafico.draw_line((90, 25), (90, 255), color="#6b4f3a", width=5)
    grafico.draw_line((90, 255), (205, 255), color="#6b4f3a", width=5)
    grafico.draw_line((205, 255), (205, 225), color="#6b4f3a", width=4)

    cor_boneco = "#263238"
    if erros >= 1:
        grafico.draw_oval(
            (185, 185),
            (225, 225),
            line_color=cor_boneco,
            line_width=3,
        )
    if erros >= 2:
        grafico.draw_line((205, 185), (205, 115), color=cor_boneco, width=3)
    if erros >= 3:
        grafico.draw_line((205, 165), (172, 138), color=cor_boneco, width=3)
    if erros >= 4:
        grafico.draw_line((205, 165), (238, 138), color=cor_boneco, width=3)
    if erros >= 5:
        grafico.draw_line((205, 115), (174, 75), color=cor_boneco, width=3)
    if erros >= 6:
        grafico.draw_line((205, 115), (236, 75), color=cor_boneco, width=3)


def main() -> None:
    """Carrega os dados e executa o loop de eventos da interface."""
    pasta = Path(__file__).resolve().parent
    arquivo_palavras = pasta / "palavras.txt"
    arquivo_estatisticas = pasta / "estatisticas.json"

    try:
        palavras = carregar_palavras(arquivo_palavras)
        if len(palavras) < 50:
            raise ValueError(
                "O arquivo palavras.txt precisa conter pelo menos 50 palavras."
            )
    except (OSError, ValueError) as erro:
        sg.popup_error(f"Não foi possível iniciar o jogo:\n{erro}")
        return

    estatisticas = carregar_estatisticas(arquivo_estatisticas)
    palavra = ""
    letras_tentadas: set[str] = set()
    erros = 0
    partida_finalizada = False
    dica_usada = False

    teclado = [
        sg.Button(
            letra,
            key=letra,
            size=(3, 1),
            pad=(2, 2),
            font=("Arial", 11, "bold"),
            button_color=("#ffffff", "#315b7d"),
        )
        for letra in ALFABETO
    ]
    linhas_teclado = [teclado[:13], teclado[13:]]

    layout = [
        [
            sg.Text(
                "JOGO DA FORCA",
                font=("Arial", 22, "bold"),
                text_color="#17324d",
                justification="center",
                expand_x=True,
            )
        ],
        [
            sg.Text(
                "INE5201 • Introdução à Ciência da Computação",
                font=("Arial", 10),
                text_color="#52616b",
                justification="center",
                expand_x=True,
            )
        ],
        [
            sg.Graph(
                canvas_size=TAMANHO_GRAFICO,
                graph_bottom_left=(0, 0),
                graph_top_right=TAMANHO_GRAFICO,
                background_color="#fffdf8",
                key="-GRAFICO-",
            ),
            sg.Column(
                [
                    [
                        sg.Text(
                            "PALAVRA",
                            font=("Arial", 11, "bold"),
                            text_color="#52616b",
                        )
                    ],
                    [
                        sg.Text(
                            "",
                            key="-PALAVRA-",
                            font=("Consolas", 22, "bold"),
                            text_color="#17324d",
                            size=(24, 2),
                            justification="center",
                        )
                    ],
                    [
                        sg.Text(
                            "",
                            key="-ERROS-",
                            font=("Arial", 12, "bold"),
                            text_color="#a23b3b",
                        )
                    ],
                    [
                        sg.Text(
                            "",
                            key="-TENTADAS-",
                            font=("Arial", 10),
                            size=(32, 2),
                        )
                    ],
                    [
                        sg.Text(
                            "",
                            key="-ESTATISTICAS-",
                            font=("Arial", 10, "bold"),
                            text_color="#315b7d",
                        )
                    ],
                ],
                vertical_alignment="center",
                pad=(10, 0),
            ),
        ],
        [
            sg.Text(
                "Escolha uma letra:",
                font=("Arial", 11, "bold"),
                text_color="#17324d",
            )
        ],
        *linhas_teclado,
        [
            sg.Button("Novo jogo", key="-NOVO-", size=(12, 1)),
            sg.Button("Dica", key="-DICA-", size=(10, 1)),
            sg.Button("Desistir", key="-DESISTIR-", size=(10, 1)),
            sg.Button("Sair", key="-SAIR-", size=(8, 1)),
        ],
        [
            sg.Text(
                "",
                key="-STATUS-",
                size=(70, 2),
                font=("Arial", 11, "bold"),
                justification="center",
                expand_x=True,
            )
        ],
    ]

    janela = sg.Window(
        "Jogo da Forca — INE5201",
        layout,
        finalize=True,
        resizable=False,
        margins=(18, 16),
        element_justification="center",
    )
    grafico = janela["-GRAFICO-"]

    def atualizar_estatisticas_na_tela() -> None:
        janela["-ESTATISTICAS-"].update(
            f"Vitórias: {estatisticas['vitorias']}   "
            f"Derrotas: {estatisticas['derrotas']}"
        )

    def atualizar_tela() -> None:
        janela["-PALAVRA-"].update(
            atualizar_display(palavra, letras_tentadas)
        )
        janela["-ERROS-"].update(
            f"Erros: {erros}/{MAX_ERROS}   "
            f"Tentativas restantes: {MAX_ERROS - erros}"
        )
        if letras_tentadas:
            texto_tentadas = ", ".join(sorted(letras_tentadas))
        else:
            texto_tentadas = "nenhuma"
        janela["-TENTADAS-"].update(f"Letras tentadas: {texto_tentadas}")
        desenhar_boneco(grafico, erros)

    def iniciar_partida() -> None:
        nonlocal palavra, letras_tentadas, erros, partida_finalizada, dica_usada
        palavra = escolher_palavra(palavras)
        letras_tentadas = set()
        erros = 0
        partida_finalizada = False
        dica_usada = False
        for letra in ALFABETO:
            janela[letra].update(disabled=False)
        janela["-DICA-"].update(disabled=False)
        janela["-DESISTIR-"].update(disabled=False)
        janela["-STATUS-"].update("Clique em uma letra para começar.")
        atualizar_estatisticas_na_tela()
        atualizar_tela()

    def encerrar_partida(vitoria: bool, mensagem: str) -> None:
        nonlocal partida_finalizada
        if partida_finalizada:
            return

        partida_finalizada = True
        chave = "vitorias" if vitoria else "derrotas"
        estatisticas[chave] += 1
        try:
            salvar_estatisticas(
                estatisticas["vitorias"],
                estatisticas["derrotas"],
                arquivo_estatisticas,
            )
        except OSError as erro:
            sg.popup_error(f"Não foi possível salvar as estatísticas:\n{erro}")

        if not vitoria:
            janela["-PALAVRA-"].update(" ".join(palavra))
        janela["-STATUS-"].update(
            f"{mensagem} Palavra: {palavra}",
            text_color="#276749" if vitoria else "#a23b3b",
        )
        for letra in ALFABETO:
            janela[letra].update(disabled=True)
        janela["-DICA-"].update(disabled=True)
        janela["-DESISTIR-"].update(disabled=True)
        atualizar_estatisticas_na_tela()

    iniciar_partida()

    while True:
        evento, _valores = janela.read()
        if evento in (sg.WIN_CLOSED, "-SAIR-"):
            break

        if evento == "-NOVO-":
            iniciar_partida()
            continue

        if evento == "-DESISTIR-" and not partida_finalizada:
            erros = MAX_ERROS
            atualizar_tela()
            encerrar_partida(False, "Você desistiu.")
            continue

        if evento == "-DICA-" and not partida_finalizada and not dica_usada:
            letra_dica = obter_letra_dica(palavra, letras_tentadas)
            if letra_dica is None:
                janela["-STATUS-"].update("Não há mais letras para revelar.")
                continue

            dica_usada = True
            letras_tentadas.add(letra_dica)
            janela[letra_dica].update(disabled=True)
            janela["-DICA-"].update(disabled=True)
            atualizar_tela()
            janela["-STATUS-"].update(
                f"Dica: a letra {letra_dica} foi revelada sem penalidade."
            )
            if verificar_vitoria(palavra, letras_tentadas):
                encerrar_partida(True, "Você venceu!")
            continue

        if (
            isinstance(evento, str)
            and len(evento) == 1
            and evento in ALFABETO
            and not partida_finalizada
        ):
            if evento in letras_tentadas:
                continue

            letras_tentadas.add(evento)
            janela[evento].update(disabled=True)
            if evento not in palavra:
                erros += 1

            atualizar_tela()
            if verificar_vitoria(palavra, letras_tentadas):
                encerrar_partida(True, "Você venceu!")
            elif erros >= MAX_ERROS:
                encerrar_partida(False, "Fim de jogo.")
            elif evento in palavra:
                janela["-STATUS-"].update("Boa! Essa letra aparece na palavra.")
            else:
                janela["-STATUS-"].update("Essa letra não aparece. Tente outra.")

    janela.close()


if __name__ == "__main__":
    main()
