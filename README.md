# Jogo da Forca — Tarefa 03 (INE5201)

Jogo clássico em Python com interface gráfica, teclado virtual e palavras lidas de
`palavras.txt`. O projeto foi organizado em módulos para deixar a lógica testável
separadamente da interface.

## Requisitos

- Python 3.10 ou superior
- PySimpleGUI ou a alternativa compatível FreeSimpleGUI

O código tenta importar PySimpleGUI primeiro e usa FreeSimpleGUI como alternativa.
Para instalar a dependência pública recomendada:

```bash
python -m pip install -r requirements.txt
```

## Como executar

Deixe `forca_gui.py`, `hangman_logic.py` e `palavras.txt` na mesma pasta. No
terminal, dentro da pasta do projeto, execute:

```bash
python forca_gui.py
```

No Windows, se o comando `python` não funcionar, tente `py forca_gui.py`.

## Como jogar

- Clique em uma letra do teclado virtual para tentar adivinhar a palavra.
- O jogo aceita até seis erros e desenha uma parte do boneco a cada erro.
- **Dica** revela uma letra sem penalidade, uma vez por partida.
- **Novo jogo** inicia outra partida; **Desistir** encerra a partida atual.
- Vitórias e derrotas são salvas em `estatisticas.json` na primeira finalização.
- `estatisticas.json` é local e ignorado pelo Git para não publicar resultados pessoais.

## Arquivos

| Arquivo | Função |
| --- | --- |
| `forca_gui.py` | Interface gráfica e loop de eventos |
| `hangman_logic.py` | Leitura, sorteio, máscara, vitória, dicas e estatísticas |
| `palavras.txt` | Mais de 50 palavras, uma por linha |
| `requirements.txt` | Dependência gráfica |
| `tests/test_hangman_logic.py` | Testes da lógica e dos arquivos |

## Testes

Execute na pasta do repositório:

```bash
python -m unittest discover -s tests -v
```

## Checklist da tarefa

- [x] Palavra oculta, teclado A–Z, boneco em seis partes e contador de erros
- [x] Mensagens de vitória e derrota, novo jogo, desistir e dica
- [x] Leitura aleatória de arquivo com mais de 50 palavras
- [x] Validação de letras repetidas e estatísticas persistentes
- [x] Repositório público, README e histórico com pelo menos cinco commits

## Registro do GitHub Copilot

Complete este trecho com a sua experiência real no VS Code. Descreva uma sugestão
que você pediu ao GitHub Copilot, o que aceitou ou alterou e como verificou o
resultado. Não registre uma sugestão que não tenha usado ou testado.

- Sugestão solicitada:
- O que foi aproveitado ou modificado:
- Como o resultado foi verificado:

## Capturas para a entrega no Moodle

Execute o jogo no seu computador e capture pelo menos a tela inicial e uma partida
em andamento. Anexe as capturas junto ao link do repositório no Moodle, conforme
as instruções da disciplina.
