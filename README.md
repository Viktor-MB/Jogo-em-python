# Rogue AP2 - Jogo em Python

Um jogo no estilo **roguelike** feito em Python com **pygame**, para dois jogadores no mesmo teclado. Explore uma masmorra 10×10, enfrente monstros, sobreviva a armadilhas e seja o primeiro a derrotar o **Chefe** que guarda o tesouro.

<!-- Dica: adicione aqui um print do jogo, por exemplo:
![Tela do jogo](docs/screenshot.png)
-->

---

## Índice

- [Funcionalidades](#funcionalidades)
- [Requisitos](#requisitos)
- [Como executar](#como-executar)
- [Como jogar](#como-jogar)
- [Estrutura do projeto](#estrutura-do-projeto)
- [Próximos passos](#próximos-passos)
- [Créditos](#créditos)

---

## Funcionalidades

- **Co-op local (2 jogadores)** com sistema de turnos alternados
- **Classes de personagem**: Guerreiro (mais força) ou Tank (mais vida e defesa)
- **Combate automático** contra monstros que aparecem aleatoriamente
- **Variedade de inimigos**: Aranha, Esqueleto, Golem e um Chefe final
- **Sistema de nível e XP** com aumento de atributos ao subir de nível
- **Armadilhas** com efeitos variados (dano, veneno, perda de atributos e até morte instantânea)
- **Poção** escondida no mapa que dá um bônus aleatório
- **Obstáculos** gerados aleatoriamente a cada partida
- **Salvar e carregar** a partida em JSON
- **Relógio e contador de turnos** na tela
- **Música de fundo** e efeito sonoro ao subir de nível

---

## Requisitos

- **Python 3.10 ou superior** (o código usa `match/case`)
- **pygame**

---

## Como executar

```bash
# 1. Clone o repositório
git clone https://github.com/Viktor-MB/Jogo-em-python.git
cd Jogo-em-python

# 2. Instale o pygame
pip install pygame

# 3. Entre na pasta do jogo e execute
cd "ROGUE AP2"
python main.py
```

> **Importante:** execute o jogo **de dentro da pasta `ROGUE AP2`**. Os caminhos dos sons (`assets/som`) e do save (`out/save.json`) são relativos à pasta atual, então rodar de outro lugar gera erro.

No Windows, também dá para usar `py main.py`. Se você usa o VS Code, a tarefa padrão de build (`Ctrl+Shift+B`) já roda o jogo.

---

## Como jogar

### Início da partida

1. Digite o nome do **Jogador 1** e pressione Enter.
2. Escolha a classe dele clicando em **Guerreiro** ou **Tank**.
3. Repita para o **Jogador 2**.

O Jogador 1 começa no canto superior esquerdo e o Jogador 2 no canto inferior direito.

### Controles

| Ação | Jogador 1 | Jogador 2 |
|---|---|---|
| Mover para cima | `W` | `↑` |
| Mover para baixo | `S` | `↓` |
| Mover para a esquerda | `A` | `←` |
| Mover para a direita | `D` | `→` |

| Tecla | Função |
|---|---|
| `P` | Salvar o jogo |
| `O` | Carregar o último jogo salvo |
| `Q` | Sair do jogo |

Os jogadores se revezam: cada um faz um movimento por turno.

### Legenda do mapa

| Símbolo | Significado |
|---|---|
| `@` | Jogador 1 |
| `#` | Jogador 2 |
| `X` (vermelho) | Tesouro, guardado pelo Chefe |
| `%` | Poção |
| `O` | Obstáculo (não dá para atravessar) |
| `.` | Chão livre |

### O que pode acontecer a cada passo

| Evento | Chance |
|---|---|
| Nada | 40% |
| Encontro com monstro | 40% |
| Armadilha | 20% |

**Monstros:** a Aranha é a mais comum e a mais fraca, o Esqueleto aparece com menos frequência, e o Golem é raro, porém resistente. Monstros mais fortes dão mais XP.

**Armadilhas:** podem causar dano, envenenar (dano por vários turnos), reduzir força ou defesa, ou, raramente, matar na hora.

**Poção:** ao pegá-la, você ganha um destes efeitos:
- dobra a vida máxima e recupera toda a vida;
- +15 de força;
- +10 de defesa.

**Níveis:** cada nível exige `5 × nível atual` de XP. Ao subir, você ganha +10 de vida máxima, +2 de força, +2 de defesa e recupera a vida toda.

### Vitória e derrota

- **Vitória:** chegue ao tesouro (`X`) e derrote o Chefe.
- **Derrota:** sua vida chega a zero por combate, veneno ou armadilha.

---

## Estrutura do projeto

```
ROGUE AP2/
├── main.py                  # Ponto de entrada do jogo
├── assets/som/              # Música de fundo e efeitos sonoros
├── out/save.json            # Arquivo de save
└── jogo/
    ├── gui/                 # Telas, menus, relógio e contador de turnos
    ├── mecanicas/           # Loop principal, combate, armadilhas, som e save
    └── personagens/
        ├── aventureiro/     # Classe base, Guerreiro e Tank
        ├── inimigos/        # Inimigo base, Aranha, Esqueleto, Golem e Chefe
        ├── tesouro.py
        ├── pocao.py
        └── obstaculo.py
```

Os arquivos `backlog.md` e `pedido_ap2.md` trazem a lista de tarefas do projeto e os requisitos da avaliação (AP2).

---

## Próximos passos

Algumas ideias do backlog que ainda podem ser implementadas:

- [ ] Timer para encontrar o tesouro
- [ ] Imagens para os monstros
- [ ] Inventário, itens e equipamentos
- [ ] Loja e sistema monetário
- [ ] Mapa maior, com várias salas e níveis de masmorra
- [ ] Movimentação dos monstros
- [ ] Níveis de dificuldade

---

## Créditos

Projeto desenvolvido por [Viktor-MB](https://github.com/Viktor-MB) como trabalho acadêmico (AP2).

Efeitos sonoros e música: [OpenGameArt](https://opengameart.org/) <!-- adicione aqui o nome dos autores e o link de cada som -->.
