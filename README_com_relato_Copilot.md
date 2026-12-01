# README com relato do Copilot — Tarefa 03
# Jogo da Forca (Hangman)

Trabalho prático desenvolvido para a disciplina de Introdução à Ciência da Computação da Universidade Federal de Santa Catarina (UFSC). O projeto consiste na implementação do clássico jogo da forca em Python, integrando regras de validação de letras, sorteio de palavras a partir de arquivo externo, sistema de dicas, registro de estatísticas e uma interface gráfica interativa.

## Tecnologias Utilizadas

* **Python 3** (linguagem de programação)
* **Tkinter** (Biblioteca para construção da interface gráfica do usuário — *ajuste caso tenha usado FreeSimpleGUI ou Pygame*)
* **Git & GitHub** (Controle de versão e versionamento em blocos sequenciais)

## Como Executar

1. Certifique-se de possuir o Python instalado em seu ambiente.
2. Verifique se os arquivos principais (`forca_gui.py`, `hangman_logic.py` e `palavras.txt`) estão no mesmo diretório.
3. Execute o script principal através do terminal:

```bash
python forca_gui.py
```

---

**Relato de uso do GitHub Copilot:**

O GitHub Copilot foi utilizado como assistente de inteligência artificial durante o desenvolvimento da Tarefa (Jogo da Forca) para auxiliar nas seguintes etapas:

1. Sugestão e estruturação inicial da lógica do jogo (`hangman_logic.py`), incluindo o sorteio de palavras do arquivo `palavras.txt` e o controle de tentativas.
2. Apoio na implementação do sistema de dicas e na gravação persistente das estatísticas das partidas.
3. Auxílio na criação dos testes automatizados (`tests/test_hangman_logic.py`) para validar as regras de vitória, derrota e entrada de caracteres.
4. Suporte na montagem do layout interativo (`forca_gui.py`), incluindo o teclado virtual e o desenho progressivo da forca conforme os erros do jogador.
